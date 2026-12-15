import json

from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import Client, TestCase
from django.urls import reverse


class LogoutSecurityTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='logout-user', password='test-password-123')

    def test_logout_rejects_get_requests(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_logout_works_with_post(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class ValidationEndpointSecurityTests(TestCase):
    def test_validation_endpoints_require_csrf(self):
        client = Client(enforce_csrf_checks=True)
        for name, payload in (
            ('validate-username', {'username': 'someone'}),
            ('validate_email', {'email': 'someone@example.com'}),
        ):
            with self.subTest(name=name):
                response = client.post(
                    reverse(name), data=json.dumps(payload), content_type='application/json',
                )
                self.assertEqual(response.status_code, 403)

    def test_validation_endpoints_handle_malformed_json(self):
        response = self.client.post(reverse('validate_email'), data='not-json', content_type='application/json')
        self.assertEqual(response.status_code, 400)
        response = self.client.post(reverse('validate-username'), data='{}', content_type='application/json')
        self.assertEqual(response.status_code, 400)


class RegistrationValidationTests(TestCase):
    def test_registration_rejects_weak_password(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser', 'email': 'newuser@example.com', 'password': '123',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='newuser').exists())

    def test_registration_rejects_invalid_email(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser', 'email': 'not-an-email', 'password': 'Very-Strong-Pass-42!',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='newuser').exists())

    def test_registration_rejects_duplicate_username_case_insensitive(self):
        User.objects.create_user(username='TakenUser', password='Very-Strong-Pass-42!')
        response = self.client.post(reverse('register'), {
            'username': 'takenuser', 'email': 'fresh@example.com', 'password': 'Very-Strong-Pass-42!',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.filter(username__iexact='takenuser').count(), 1)


class LoginThrottleTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user(username='throttle-user', password='Correct-Pass-42!')

    def tearDown(self):
        cache.clear()

    def test_repeated_failures_are_throttled(self):
        for _ in range(5):
            response = self.client.post(reverse('login'), {'username': 'throttle-user', 'password': 'wrong'})
            self.assertEqual(response.status_code, 200)
        response = self.client.post(reverse('login'), {'username': 'throttle-user', 'password': 'Correct-Pass-42!'})
        self.assertEqual(response.status_code, 429)
