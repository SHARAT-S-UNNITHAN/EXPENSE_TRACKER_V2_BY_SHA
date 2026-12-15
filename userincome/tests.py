from datetime import date
from io import BytesIO

import openpyxl
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from expenses.models import Expense

from .models import Source, UserIncome


class IncomeOwnershipSecurityTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username='income-owner', password='test-password-1')
        self.other_user = User.objects.create_user(username='income-other', password='test-password-2')
        self.income = UserIncome.objects.create(
            owner=self.owner,
            amount=900.0,
            date=date(2026, 1, 10),
            description='Private salary record',
            source='Salary',
        )
        self.client.force_login(self.other_user)

    def test_other_user_cannot_open_income_edit_page(self):
        response = self.client.get(reverse('income-edit', args=[self.income.pk]))
        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_delete_income(self):
        response = self.client.post(reverse('income-delete', args=[self.income.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(UserIncome.objects.filter(pk=self.income.pk).exists())

    def test_export_requires_authentication(self):
        self.client.logout()
        response = self.client.get(
            reverse('export_csv'),
            {'start_date': '2026-01-01', 'end_date': '2026-01-31'},
        )
        self.assertEqual(response.status_code, 302)

    def test_csv_export_contains_only_requesting_users_records(self):
        response = self.client.get(
            reverse('export_csv'),
            {'start_date': '2026-01-01', 'end_date': '2026-01-31'},
        )
        self.assertEqual(response.status_code, 200)
        csv_text = response.content.decode('utf-8')
        self.assertNotIn('Private salary record', csv_text)
        self.assertNotIn('900.0', csv_text)


class IncomeValidationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='income-user', password='test-password-123')
        self.client.force_login(self.user)
        self.source = Source.objects.create(name='Salary', owner=self.user)

    def _payload(self, **overrides):
        payload = {
            'amount': '1500',
            'description': 'Monthly salary',
            'source': self.source.name,
            'income_date': date.today().isoformat(),
        }
        payload.update(overrides)
        return payload

    def test_add_income_rejects_negative_amount(self):
        response = self.client.post(reverse('add-income'), self._payload(amount='-5'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(UserIncome.objects.count(), 0)

    def test_add_income_rejects_source_not_owned_by_user(self):
        other = User.objects.create_user(username='income-other-src', password='test-password-123')
        Source.objects.create(name='Foreign Source', owner=other)
        response = self.client.post(reverse('add-income'), self._payload(source='Foreign Source'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(UserIncome.objects.count(), 0)

    def test_add_income_saves_valid_record(self):
        response = self.client.post(reverse('add-income'), self._payload())
        self.assertEqual(response.status_code, 302)
        self.assertEqual(UserIncome.objects.get().owner, self.user)

    def test_exports_reject_invalid_dates(self):
        for name in ('export_pdf', 'export_csv', 'export_xlsx'):
            with self.subTest(name=name):
                response = self.client.get(reverse(name), {'start_date': 'bad', 'end_date': '2026-01-31'})
                self.assertEqual(response.status_code, 400)
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 400)

    def test_generate_report_rejects_reversed_range(self):
        response = self.client.post(
            reverse('generate-report'),
            {'start_date': '2026-02-01', 'end_date': '2026-01-01'},
        )
        self.assertEqual(response.status_code, 302)

    def test_summary_monthly_ignores_same_month_previous_year(self):
        today = date.today()
        UserIncome.objects.create(owner=self.user, amount=100, date=today, description='now', source='Salary')
        try:
            last_year = today.replace(year=today.year - 1)
        except ValueError:
            last_year = today.replace(year=today.year - 1, day=28)
        UserIncome.objects.create(owner=self.user, amount=999, date=last_year, description='old', source='Salary')
        response = self.client.get(reverse('income-summary'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['monthly_income'], 100)

    def test_get_monthly_income_accumulates_entries(self):
        today = date.today()
        UserIncome.objects.create(owner=self.user, amount=100, date=today, description='a', source='Salary')
        UserIncome.objects.create(owner=self.user, amount=50, date=today, description='b', source='Salary')
        response = self.client.get(reverse('get_monthly_data'))
        self.assertEqual(response.json()['monthly_data'][today.month - 1], 150)


class ExportFormulaInjectionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='export-user', password='test-password-123')
        self.client.force_login(self.user)
        UserIncome.objects.create(
            owner=self.user, amount=100, date=date.today(),
            source='=HYPERLINK("http://example.invalid")', description='income',
        )
        Expense.objects.create(
            owner=self.user, amount=20, date=date.today(),
            category='+cmd|calc', description='expense',
        )
        self.params = {'start_date': date.today().isoformat(), 'end_date': date.today().isoformat()}

    def test_csv_neutralises_formula_like_cells(self):
        response = self.client.get(reverse('export_csv'), self.params)
        self.assertEqual(response.status_code, 200)
        body = response.content.decode('utf-8')
        self.assertIn("'=HYPERLINK", body)
        self.assertNotIn(',=HYPERLINK', body)
        self.assertIn("'+cmd|calc", body)
        self.assertNotIn(',+cmd|calc', body)

    def test_xlsx_stores_formula_like_cells_as_text(self):
        response = self.client.get(reverse('export_xlsx'), self.params)
        self.assertEqual(response.status_code, 200)
        workbook = openpyxl.load_workbook(BytesIO(response.content), data_only=False)
        sheet = workbook.active
        values = [cell.value for row in sheet.iter_rows() for cell in row]
        self.assertIn('\'=HYPERLINK("http://example.invalid")', values)
        self.assertIn("'+cmd|calc", values)
