from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import UserPreference


class PreferenceValidationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='pref-user', password='test-password-123')
        self.client.force_login(self.user)

    def test_currency_rejects_value_not_in_list(self):
        self.client.post(reverse('preferences'), {'currency': 'FAKE - 999'})
        self.assertFalse(UserPreference.objects.filter(user=self.user).exists())

    def test_currency_accepts_listed_value(self):
        response = self.client.post(reverse('preferences'), {'currency': 'USD - United States Dollar'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            UserPreference.objects.get(user=self.user).currency,
            'USD - United States Dollar',
        )
