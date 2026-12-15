import json
import logging
import re

from django.contrib import auth, messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.mail import EmailMessage
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.views import View
from validate_email import validate_email

from .utils import account_activation_token

logger = logging.getLogger(__name__)

USERNAME_RE = re.compile(r'^[A-Za-z0-9_]{3,150}$')
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')

# Failed-login throttling (per username + client IP).
LOGIN_MAX_ATTEMPTS = 5
LOGIN_LOCKOUT_SECONDS = 15 * 60

# Limit activation-email sends per client IP so registration cannot be abused
# to flood arbitrary inboxes or exhaust the configured mail quota.
REGISTRATION_MAX_EMAILS = 10
REGISTRATION_WINDOW_SECONDS = 60 * 60


def _client_ip(request):
    # REMOTE_ADDR cannot be spoofed by the client (unlike X-Forwarded-For unless
    # a trusted reverse proxy is configured), so use it for throttling.
    return request.META.get('REMOTE_ADDR', 'unknown')


def _read_json_object(request):
    try:
        data = json.loads(request.body or b'{}')
    except (ValueError, TypeError):
        return None
    return data if isinstance(data, dict) else None


class EmailValidationView(View):
    def post(self, request):
        data = _read_json_object(request)
        if data is None:
            return JsonResponse({'emailerror': 'Invalid request'}, status=400)
        email = str(data.get('email', '')).strip()
        if len(email) > 254 or not EMAIL_RE.match(email) or not validate_email(email):
            return JsonResponse({'emailerror': 'Email is invalid'}, status=400)
        if User.objects.filter(email__iexact=email).exists():
            return JsonResponse({'emailerror': 'sorry email in use, choose another one'}, status=409)
        return JsonResponse({'email_valid': True})


class UsernameValidationView(View):
    def post(self, request):
        data = _read_json_object(request)
        if data is None:
            return JsonResponse({'usernameerror': 'Invalid request'}, status=400)
        username = str(data.get('username', '')).strip()
        if not username.isalnum() or not USERNAME_RE.match(username):
            return JsonResponse(
                {'usernameerror': 'username should be 3-150 alphanumeric characters'},
                status=400,
            )
        if User.objects.filter(username__iexact=username).exists():
            return JsonResponse({'usernameerror': 'sorry username in use, choose another one'}, status=409)
        return JsonResponse({'username_valid': True})


class RegistrationView(View):
    def get(self, request):
        return render(request, 'authentication/register.html')

    def post(self, request):
        username = (request.POST.get('username') or '').strip()
        email = (request.POST.get('email') or '').strip()
        password = request.POST.get('password') or ''
        context = {
            'fieldValues': {'username': username, 'email': email}
        }

        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return render(request, 'authentication/register.html', context)
        if not USERNAME_RE.match(username):
            messages.error(request, 'Username must be 3-150 alphanumeric characters or underscores.')
            return render(request, 'authentication/register.html', context)
        if len(email) > 254 or not EMAIL_RE.match(email) or not validate_email(email):
            messages.error(request, 'Please enter a valid email address.')
            return render(request, 'authentication/register.html', context)
        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, 'Sorry, that username is already in use.')
            return render(request, 'authentication/register.html', context)
        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'Sorry, that email is already in use.')
            return render(request, 'authentication/register.html', context)

        try:
            validate_password(password)
        except ValidationError as validation_error:
            for error in validation_error.messages:
                messages.error(request, error)
            return render(request, 'authentication/register.html', context)

        throttle_key = f'registration-emails:{_client_ip(request)}'
        emails_sent = cache.get(throttle_key, 0)
        if emails_sent >= REGISTRATION_MAX_EMAILS:
            messages.error(
                request,
                'Too many registration attempts from this address. Please try again later.',
            )
            return render(request, 'authentication/register.html', context)

        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    is_active=False,
                )
                uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
                link = reverse('activate', kwargs={
                    'uidb64': uidb64, 'token': account_activation_token.make_token(user)
                })
                activate_url = request.build_absolute_uri(link)
                email_body = (
                    'Hi ' + user.username +
                    ' please use this link to verify your account\n' + activate_url
                )
                EmailMessage(
                    'Activate Your account',
                    email_body,
                    None,
                    [email],
                ).send(fail_silently=False)
        except Exception:
            # Rolling back keeps the username/email free so the user can retry.
            logger.exception('Registration failed for username=%s', username)
            messages.error(
                request,
                'We could not complete registration. Please try again in a moment.',
            )
            return render(request, 'authentication/register.html', context)

        cache.set(throttle_key, emails_sent + 1, REGISTRATION_WINDOW_SECONDS)
        messages.success(
            request,
            'Account created successfully. An email with activation link has been sent to your email.',
        )
        return render(request, 'authentication/register.html')


class LoginView(View):
    def get(self, request):
        return render(request, 'authentication/login.html')

    def post(self, request):
        username = (request.POST.get('username') or '').strip()
        password = request.POST.get('password') or ''
        if not username or not password:
            messages.error(request, "Please fill all fields")
            return render(request, "authentication/login.html", {'fieldValues': {'username': username}})

        throttle_key = f'login-failures:{_client_ip(request)}:{username.lower()}'
        failures = cache.get(throttle_key, 0)
        if failures >= LOGIN_MAX_ATTEMPTS:
            messages.error(request, "Too many failed login attempts. Please try again later.")
            return render(request, "authentication/login.html", {'fieldValues': {'username': username}}, status=429)

        user = auth.authenticate(username=username, password=password)
        if user is None:
            cache.set(throttle_key, failures + 1, LOGIN_LOCKOUT_SECONDS)
            messages.error(request, "Invalid credentials, try again")
            return render(request, "authentication/login.html", {'fieldValues': {'username': username}})

        if not user.is_active:
            messages.error(request, 'Account is not active, Please check your email')
            return render(request, 'authentication/login.html', {'fieldValues': {'username': username}})

        cache.delete(throttle_key)
        auth.login(request, user)
        messages.success(request, "Welcome, " + user.username + " you are now logged in")
        return redirect('expenses')


class VerificationView(View):
    def get(self, request, uidb64, token):
        try:
            user_id = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=user_id)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            messages.error(request, 'The activation link is invalid.')
            return redirect('login')

        if not account_activation_token.check_token(user, token):
            messages.info(request, 'This activation link has already been used or is invalid.')
            return redirect('login')
        if user.is_active:
            return redirect('login')

        user.is_active = True
        user.save(update_fields=['is_active'])
        messages.success(request, 'Account activated Successfully')
        return redirect('login')


class LogoutView(View):
    def post(self, request):
        auth.logout(request)
        messages.success(request, "You have been logged out")
        return redirect('login')
