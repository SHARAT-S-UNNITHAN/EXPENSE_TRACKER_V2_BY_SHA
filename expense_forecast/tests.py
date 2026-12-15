from django.test import TestCase

# Create your tests here.


from datetime import date, timedelta

from django.contrib.auth.models import User
from django.utils import timezone

from expenses.models import Expense

from .views import _forecast_context


class ForecastAggregationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='forecast-user', password='test-password-123')

    def test_forecast_preserves_expected_context_and_sums_same_day_expenses(self):
        today = timezone.localdate()
        expenses = []
        for days_ago in range(12):
            day = today - timedelta(days=days_ago)
            expenses.append(Expense(owner=self.user, amount=100 + days_ago, date=day, category='Food'))
            expenses.append(Expense(owner=self.user, amount=50, date=day, category='Transport'))

        context = _forecast_context(expenses)

        self.assertEqual(len(context['forecast_data']), 30)
        self.assertTrue(context['plot_data'])
        self.assertEqual(context['category_forecasts']['Food'], sum(100 + d for d in range(12)))
        self.assertEqual(context['category_forecasts']['Transport'], 50 * 12)
        self.assertEqual(context['forecast_data'][0]['Date'].date(), today + timedelta(days=1))
        self.assertTrue(all(
            set(row.keys()) == {'Date', 'Forecasted_Expenses'}
            for row in context['forecast_data']
        ))
