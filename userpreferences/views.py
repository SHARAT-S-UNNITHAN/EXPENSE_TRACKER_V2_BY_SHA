import json
import os

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from expenses.models import ExpenseLimit

from .models import UserPreference


def _load_currencies():
    file_path = os.path.join(settings.BASE_DIR, 'currencies.json')
    with open(file_path, 'r', encoding='utf-8') as json_file:
        return json.load(json_file)


def _currency_choices(data):
    return [{'name': k, 'value': v} for k, v in data.items()]


@login_required(login_url='/authentication/login')
def index(request):
    daily_expense_limit, _ = ExpenseLimit.objects.get_or_create(
        owner=request.user,
        defaults={'daily_expense_limit': 5000},
    )
    user_preferences = UserPreference.objects.filter(user=request.user).first()
    data = _load_currencies()
    currency_data = _currency_choices(data)

    if request.method == 'GET':
        return render(request, 'preferences/index.html', {
            'currencies': currency_data,
            'user_preferences': user_preferences,
            'daily_expense_limit': daily_expense_limit.daily_expense_limit,
        })

    if request.method != 'POST':
        return redirect('preferences')

    currency = (request.POST.get('currency') or '').strip()
    allowed = {f'{name} - {value}' for name, value in data.items()} | set(data.keys())
    previous = user_preferences.currency if user_preferences else None
    if currency not in allowed and currency != previous:
        messages.error(request, 'Please choose a currency from the list.')
        return redirect('preferences')

    if user_preferences:
        user_preferences.currency = currency
        user_preferences.save(update_fields=['currency'])
    else:
        UserPreference.objects.create(user=request.user, currency=currency)

    messages.success(request, "Changes saved successfully")
    return redirect('preferences')
