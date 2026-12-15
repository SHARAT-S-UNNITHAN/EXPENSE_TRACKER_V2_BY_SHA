from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Expense


class ExpenseOwnershipSecurityTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username='owner', password='test-password-1')
        self.other_user = User.objects.create_user(username='other', password='test-password-2')
        self.expense = Expense.objects.create(
            owner=self.owner,
            amount=125.0,
            date=date(2026, 1, 10),
            description='Private expense',
            category='Food',
        )
        self.client.force_login(self.other_user)

    def test_other_user_cannot_open_expense_edit_page(self):
        response = self.client.get(reverse('expense-edit', args=[self.expense.pk]))
        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_delete_expense(self):
        response = self.client.post(reverse('expense-delete', args=[self.expense.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Expense.objects.filter(pk=self.expense.pk).exists())

    def test_delete_endpoint_rejects_get(self):
        response = self.client.get(reverse('expense-delete', args=[self.expense.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Expense.objects.filter(pk=self.expense.pk).exists())


class ExpenseValidationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='expense-user', password='test-password-123')
        self.client.force_login(self.user)

    def _payload(self, **overrides):
        payload = {
            'amount': '25.50',
            'description': 'Lunch',
            'category': 'Food',
            'expense_date': date.today().isoformat(),
        }
        payload.update(overrides)
        return payload

    def test_add_expense_rejects_negative_amount(self):
        response = self.client.post(reverse('add-expenses'), self._payload(amount='-10'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Expense.objects.count(), 0)

    def test_add_expense_rejects_non_numeric_amount(self):
        response = self.client.post(reverse('add-expenses'), self._payload(amount='abc'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Expense.objects.count(), 0)

    def test_add_expense_rejects_future_date(self):
        response = self.client.post(reverse('add-expenses'), self._payload(expense_date='2999-01-01'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Expense.objects.count(), 0)

    def test_add_expense_saves_valid_record(self):
        response = self.client.post(reverse('add-expenses'), self._payload())
        self.assertEqual(response.status_code, 302)
        expense = Expense.objects.get()
        self.assertEqual(expense.owner, self.user)
        self.assertEqual(expense.category, 'Food')

    def test_edit_expense_future_date_uses_edit_template(self):
        expense = Expense.objects.create(
            owner=self.user, amount=10, date=date.today(), description='Old', category='Food',
        )
        response = self.client.post(
            reverse('expense-edit', args=[expense.pk]),
            self._payload(expense_date='2999-01-01'),
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'expenses/edit-expense.html')
        expense.refresh_from_db()
        self.assertEqual(expense.description, 'Old')

    def test_search_rejects_malformed_json(self):
        response = self.client.post(
            reverse('search_expenses'), data='not-json', content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)

    def test_search_returns_only_own_scoped_fields(self):
        Expense.objects.create(owner=self.user, amount=10, date=date.today(), description='Coffee', category='Food')
        response = self.client.post(
            reverse('search_expenses'), data='{"searchText": "Coffee"}', content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        rows = response.json()
        self.assertEqual(len(rows), 1)
        self.assertEqual(set(rows[0].keys()), {'amount', 'category', 'description', 'date'})

    def test_category_summary_sums_amounts(self):
        Expense.objects.create(owner=self.user, amount=10, date=date.today(), description='a', category='Food')
        Expense.objects.create(owner=self.user, amount=15, date=date.today(), description='b', category='Food')
        response = self.client.get(reverse('expense_category_summary'))
        self.assertEqual(response.json()['expense_category_data']['Food'], 25.0)

    def test_set_expense_limit_rejects_invalid_value(self):
        response = self.client.post(reverse('set-daily-expense-limit'), {'daily_expense_limit': 'abc'})
        self.assertEqual(response.status_code, 302)
        self.assertFalse(self.user.expenselimit_set.exists())

    def test_set_expense_limit_accepts_positive_integer(self):
        self.client.post(reverse('set-daily-expense-limit'), {'daily_expense_limit': '750'})
        self.assertEqual(self.user.expenselimit_set.get().daily_expense_limit, 750)
