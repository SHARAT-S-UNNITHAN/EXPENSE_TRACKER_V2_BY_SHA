from django.urls import path

from .views import (
    EmailValidationView,
    LoginView,
    LogoutView,
    RegistrationView,
    UsernameValidationView,
    VerificationView,
)

urlpatterns = [
    path('register/', RegistrationView.as_view(), name="register"),
    # These JSON endpoints are CSRF-protected; register.js sends the CSRF token.
    path('validate-username', UsernameValidationView.as_view(), name="validate-username"),
    path('validate-email', EmailValidationView.as_view(), name="validate_email"),
    path('login/', LoginView.as_view(), name="login"),
    path('activate/<uidb64>/<token>', VerificationView.as_view(), name="activate"),
    path('logout/', LogoutView.as_view(), name="logout"),
]
