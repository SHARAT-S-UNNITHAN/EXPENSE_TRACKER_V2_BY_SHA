import datetime
import json
import logging
import math

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from userpreferences.models import UserPreference

from .models import Category, Expense, ExpenseLimit

logger = logging.getLogger(__name__)

MAX_AMOUNT = 1_000_000_000
MAX_DESCRIPTION_LENGTH = 2000


def parse_amount(raw):
    """Return a finite, positive amount as float, or None when invalid."""
    try:
        value = float(str(raw).strip())
    except (TypeError, ValueError):
        return None
    if not math.isfinite(value) or value <= 0 or value > MAX_AMOUNT:
        return None
    return value


def _parse_date(raw):
    try:
        return datetime.datetime.strptime(str(raw).strip(), '%Y-%m-%d').date()
    except (TypeError, ValueError):
        return None


def _read_search_text(request):
    try:
        payload = json.loads(request.body or b'{}')
    except (ValueError, TypeError):
        return None
    if not isinstance(payload, dict):
        return None
    value = payload.get('searchText')
    if not isinstance(value, str):
        return None
    return value.strip()[:100]


@login_required(login_url='/authentication/login')
def search_expenses(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    search_str = _read_search_text(request)
    if search_str is None:
        return JsonResponse({'error': 'Invalid search request'}, status=400)
    if not search_str:
        return JsonResponse([], safe=False)

    expenses = Expense.objects.filter(owner=request.user).filter(
        Q(amount__istartswith=search_str)
        | Q(date__istartswith=search_str)
        | Q(description__icontains=search_str)
        | Q(category__icontains=search_str)
    ).values('amount', 'category', 'description', 'date')
    return JsonResponse(list(expenses), safe=False)


@login_required(login_url='/authentication/login')
def index(request):
    expenses = Expense.objects.filter(owner=request.user)

    sort_order = request.GET.get('sort')
    ordering = {
        'amount_asc': 'amount',
        'amount_desc': '-amount',
        'date_asc': 'date',
        'date_desc': '-date',
    }.get(sort_order, '-date')
    expenses = expenses.order_by(ordering)

    paginator = Paginator(expenses, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    currency = None
    preference = UserPreference.objects.filter(user=request.user).first()
    if preference is not None:
        currency = preference.currency

    context = {
        'expenses': page_obj,
        'page_obj': page_obj,
        'currency': currency,
        'total': page_obj.paginator.num_pages,
        'sort_order': sort_order,
    }
    return render(request, 'expenses/index.html', context)


@login_required(login_url='/authentication/login')
def add_expense(request):
    categories = Category.objects.all()
    context = {
        'categories': categories,
        'values': request.POST,
    }
    if request.method == 'GET':
        return render(request, 'expenses/add_expense.html', context)

    if request.method != 'POST':
        return redirect('add-expenses')

    amount = parse_amount(request.POST.get('amount'))
    description = (request.POST.get('description') or '').strip()
    predicted_category = (request.POST.get('category') or '').strip()
    expense_date = _parse_date(request.POST.get('expense_date'))

    def error(message):
        messages.error(request, message)
        return render(request, 'expenses/add_expense.html', context)

    if not request.POST.get('amount'):
        return error('Amount is required')
    if amount is None:
        return error('Amount must be a positive number')
    if not description:
        return error('Description is required')
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return error('Description is too long')
    if not predicted_category:
        return error('Category is required')
    if len(predicted_category) > 266:
        return error('Category is too long')
    if expense_date is None:
        return error('Invalid date format')
    if expense_date > datetime.date.today():
        return error('Date cannot be in the future')

    user = request.user

    limit = ExpenseLimit.objects.filter(owner=user).first()
    daily_expense_limit = limit.daily_expense_limit if limit else 5000
    try:
        total_expenses_today = get_expense_of_day(user) + amount
    except Exception:
        logger.exception('Could not compute daily expense total')
        total_expenses_today = amount

    if total_expenses_today > daily_expense_limit:
        # A failing mail server must never block saving the expense.
        try:
            send_mail(
                'Daily Expense Limit Exceeded',
                (
                    f'Hello {user.username},\n\nYour expenses for today have exceeded '
                    'your daily expense limit. Please review your expenses.'
                ),
                settings.EMAIL_HOST_USER,
                [user.email] if user.email else [],
                fail_silently=False,
            )
        except Exception:
            logger.exception('Could not send daily limit email')
        messages.warning(request, 'Your expenses for today exceed your daily expense limit')

    Expense.objects.create(
        owner=request.user,
        amount=amount,
        date=expense_date,
        category=predicted_category,
        description=description,
    )
    messages.success(request, 'Expense saved successfully')
    return redirect('expenses')


@login_required(login_url='/authentication/login')
def expense_edit(request, id):
    expense = get_object_or_404(Expense, pk=id, owner=request.user)
    categories = Category.objects.all()
    context = {
        'expense': expense,
        'values': expense,
        'categories': categories,
    }
    if request.method == 'GET':
        return render(request, 'expenses/edit-expense.html', context)
    if request.method != 'POST':
        return redirect('expense-edit', id=expense.id)

    amount = parse_amount(request.POST.get('amount'))
    description = (request.POST.get('description') or '').strip()
    category = (request.POST.get('category') or '').strip()
    expense_date = _parse_date(request.POST.get('expense_date'))

    def error(message):
        messages.error(request, message)
        return render(request, 'expenses/edit-expense.html', context)

    if not request.POST.get('amount'):
        return error('Amount is required')
    if amount is None:
        return error('Amount must be a positive number')
    if not description:
        return error('Description is required')
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return error('Description is too long')
    if not category:
        return error('Category is required')
    if len(category) > 266:
        return error('Category is too long')
    if expense_date is None:
        return error('Invalid date format')
    if expense_date > datetime.date.today():
        return error('Date cannot be in the future')

    expense.owner = request.user
    expense.amount = amount
    expense.date = expense_date
    expense.category = category
    expense.description = description
    expense.save()
    messages.success(request, 'Expense saved successfully')
    return redirect('expenses')


@login_required(login_url='/authentication/login')
@require_POST
def delete_expense(request, id):
    expense = get_object_or_404(Expense, pk=id, owner=request.user)
    expense.delete()
    messages.success(request, 'Expense removed')
    return redirect('expenses')


@login_required(login_url='/authentication/login')
def expense_category_summary(request):
    todays_date = datetime.date.today()
    six_months_ago = todays_date - datetime.timedelta(days=30 * 6)
    rows = (
        Expense.objects.filter(
            owner=request.user,
            date__gte=six_months_ago,
            date__lte=todays_date,
        )
        .values('category')
        .annotate(amount=Sum('amount'))
        .order_by('category')
    )
    finalrep = {row['category']: row['amount'] for row in rows}
    return JsonResponse({'expense_category_data': finalrep}, safe=False)


@login_required(login_url='/authentication/login')
def stats_view(request):
    return render(request, 'expenses/stats.html')


@login_required(login_url='/authentication/login')
@require_POST
def set_expense_limit(request):
    raw_limit = request.POST.get('daily_expense_limit')
    try:
        daily_expense_limit = int(str(raw_limit).strip())
    except (TypeError, ValueError):
        daily_expense_limit = None

    if daily_expense_limit is None or daily_expense_limit <= 0 or daily_expense_limit > MAX_AMOUNT:
        messages.error(request, 'Daily expense limit must be a positive whole number.')
        return redirect('preferences')

    existing_limit = ExpenseLimit.objects.filter(owner=request.user).first()
    if existing_limit:
        existing_limit.daily_expense_limit = daily_expense_limit
        existing_limit.save(update_fields=['daily_expense_limit'])
    else:
        ExpenseLimit.objects.create(owner=request.user, daily_expense_limit=daily_expense_limit)

    messages.success(request, "Daily Expense Limit Updated Successfully!")
    return redirect('preferences')


def get_expense_of_day(user):
    current_date = datetime.date.today()
    expenses = Expense.objects.filter(owner=user, date=current_date)
    return sum(expense.amount for expense in expenses)
