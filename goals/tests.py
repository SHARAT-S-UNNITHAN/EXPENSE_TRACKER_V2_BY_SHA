from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Goal


class GoalOwnershipSecurityTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username='goal-owner', password='test-password-1')
        self.other_user = User.objects.create_user(username='goal-other', password='test-password-2')
        self.goal = Goal.objects.create(
            owner=self.owner,
            name='Private savings goal',
            start_date=date(2026, 1, 1),
            end_date=date(2026, 12, 31),
            amount_to_save=Decimal('1000.00'),
            current_saved_amount=Decimal('100.00'),
        )
        self.client.force_login(self.other_user)

    def test_other_user_cannot_add_money_to_goal(self):
        response = self.client.post(
            reverse('add_amount', args=[self.goal.pk]),
            {'additional_amount': '50.00'},
        )
        self.assertEqual(response.status_code, 404)
        self.goal.refresh_from_db()
        self.assertEqual(self.goal.current_saved_amount, Decimal('100.00'))

    def test_other_user_cannot_delete_goal(self):
        response = self.client.post(reverse('delete_goal', args=[self.goal.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Goal.objects.filter(pk=self.goal.pk).exists())


class GoalValidationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='goal-validation', password='test-password-123')
        self.client.force_login(self.user)

    def test_add_goal_rejects_end_before_start(self):
        response = self.client.post(reverse('add_goal'), {
            'name': 'Holiday', 'start_date': '2026-12-31', 'end_date': '2026-01-01', 'amount_to_save': '500.00',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Goal.objects.count(), 0)

    def test_add_goal_rejects_non_positive_amount(self):
        response = self.client.post(reverse('add_goal'), {
            'name': 'Holiday', 'start_date': '2026-01-01', 'end_date': '2026-12-31', 'amount_to_save': '-5',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Goal.objects.count(), 0)

    def test_add_goal_accepts_valid_goal(self):
        response = self.client.post(reverse('add_goal'), {
            'name': 'Holiday', 'start_date': '2026-01-01', 'end_date': '2026-12-31', 'amount_to_save': '500.00',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Goal.objects.get().owner, self.user)

    def test_calculate_progress_handles_zero_target_and_clamps(self):
        goal = Goal(owner=self.user, name='x', start_date=date(2026, 1, 1), end_date=date(2026, 12, 31),
                    amount_to_save=0, current_saved_amount=0)
        self.assertEqual(goal.calculate_progress()['saved_percentage'], 0)

        goal.amount_to_save = 100
        goal.current_saved_amount = 250
        self.assertEqual(goal.calculate_progress()['saved_percentage'], 100)


from unittest.mock import patch

from django.urls import reverse


class GoalContributionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='goal-contrib', password='test-password-123')
        self.client.force_login(self.user)
        self.goal = Goal.objects.create(
            owner=self.user, name='Camera', start_date=date(2026, 1, 1),
            end_date=date(2026, 12, 31), amount_to_save='100.00',
            current_saved_amount='40.00',
        )

    @patch('goals.views.send_congratulatory_email')
    def test_add_amount_completes_and_removes_goal(self, mock_email):
        response = self.client.post(
            reverse('add_amount', args=[self.goal.pk]), {'additional_amount': '60.00'}
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Goal.objects.filter(pk=self.goal.pk).exists())
        mock_email.assert_called_once()

    def test_add_amount_rejects_overpayment(self):
        response = self.client.post(
            reverse('add_amount', args=[self.goal.pk]), {'additional_amount': '70.00'}
        )
        self.assertEqual(response.status_code, 302)
        self.goal.refresh_from_db()
        self.assertEqual(self.goal.current_saved_amount, 40)
