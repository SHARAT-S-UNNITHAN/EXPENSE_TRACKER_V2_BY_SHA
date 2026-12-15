import csv
import datetime
import json
import logging
import math
from datetime import date, timedelta
from io import BytesIO

import openpyxl
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.db.models.functions import ExtractMonth
from django.http import HttpResponse, HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import get_template
from django.utils import timezone
from django.views.decorators.http import require_POST
from xhtml2pdf import pisa

from expenses.models import Expense
from userpreferences.models import UserPreference

from .models import Source, UserIncome

logger = logging.getLogger(__name__)

MAX_AMOUNT = 1_000_000_000
MAX_DESCRIPTION_LENGTH = 2000
SPREADSHEET_FORMULA_PREFIXES = ('=', '+', '-', '@', '\t', '\r')


def _safe_spreadsheet_value(value):
    """Neutralise strings that spreadsheet apps would treat as formulas."""
    if isinstance(value, str) and value.startswith(SPREADSHEET_FORMULA_PREFIXES):
        return "'" + value
    return value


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


def _parse_date_range(params):
    """Validate start_date/end_date from GET or POST. Returns (start, end, error)."""
    start_raw = params.get('start_date')
    end_raw = params.get('end_date')
    start_date = _parse_date(start_raw)
    end_date = _parse_date(end_raw)
    if start_date is None or end_date is None:
        return None, None, 'Please provide valid start and end dates (YYYY-MM-DD).'
    if start_date > end_date:
        return None, None, 'Start date cannot be greater than end date.'
    return start_date, end_date, None


@login_required(login_url='/authentication/login')
def search_income(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    search_str = _read_search_text(request)
    if search_str is None:
        return JsonResponse({'error': 'Invalid search request'}, status=400)
    if not search_str:
        return JsonResponse([], safe=False)

    income = UserIncome.objects.filter(owner=request.user).filter(
        Q(amount__istartswith=search_str)
        | Q(date__istartswith=search_str)
        | Q(description__icontains=search_str)
        | Q(source__icontains=search_str)
    ).values('amount', 'source', 'description', 'date')
    return JsonResponse(list(income), safe=False)


@login_required(login_url='/authentication/login')
def index(request):
    income = UserIncome.objects.filter(owner=request.user)

    sort_order = request.GET.get('sort')
    ordering = {
        'amount_asc': 'amount',
        'amount_desc': '-amount',
        'date_asc': 'date',
        'date_desc': '-date',
    }.get(sort_order, '-date')
    income = income.order_by(ordering)

    paginator = Paginator(income, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    currency = None
    preference = UserPreference.objects.filter(user=request.user).first()
    if preference is not None:
        currency = preference.currency
    context = {
        'income': page_obj,
        'page_obj': page_obj,
        'currency': currency,
        'total': page_obj.paginator.num_pages,
        'sort_order': sort_order,
    }
    return render(request, 'income/index.html', context)


@login_required(login_url='/authentication/login')
def add_income(request):
    sources = Source.objects.filter(owner=request.user)
    if not sources.exists():
        messages.info(request, "you need to add income sources first in order to add income")
        return redirect('account')
    context = {
        'sources': sources,
        'values': request.POST,
    }
    if request.method == 'GET':
        return render(request, 'income/add_income.html', context)

    if request.method != 'POST':
        return redirect('add-income')

    amount = parse_amount(request.POST.get('amount'))
    description = (request.POST.get('description') or '').strip()
    source = (request.POST.get('source') or '').strip()
    income_date = _parse_date(request.POST.get('income_date'))

    def error(message):
        messages.error(request, message)
        return render(request, 'income/add_income.html', context)

    if not request.POST.get('amount'):
        return error('Amount is required')
    if amount is None:
        return error('Amount must be a positive number')
    if not description:
        return error('Description is required')
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return error('Description is too long')
    if not source or not sources.filter(name=source).exists():
        return error('Please choose one of your income sources')
    if income_date is None:
        return error('Invalid date format')
    if income_date > datetime.date.today():
        return error('Date cannot be in the future')

    UserIncome.objects.create(
        owner=request.user,
        amount=amount,
        date=income_date,
        source=source,
        description=description,
    )
    messages.success(request, 'Income saved successfully')
    return redirect('income')


@login_required(login_url='/authentication/login')
def income_edit(request, id):
    income = get_object_or_404(UserIncome, pk=id, owner=request.user)
    sources = Source.objects.filter(owner=request.user)
    context = {
        'income': income,
        'values': income,
        'sources': sources,
    }
    if request.method == 'GET':
        return render(request, 'income/edit_income.html', context)
    if request.method != 'POST':
        return redirect('income-edit', id=income.id)

    amount = parse_amount(request.POST.get('amount'))
    description = (request.POST.get('description') or '').strip()
    source = (request.POST.get('source') or '').strip()
    income_date = _parse_date(request.POST.get('income_date'))

    def error(message):
        messages.error(request, message)
        return render(request, 'income/edit_income.html', context)

    if not request.POST.get('amount'):
        return error('Amount is required')
    if amount is None:
        return error('Amount must be a positive number')
    if not description:
        return error('Description is required')
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return error('Description is too long')
    if not source or not sources.filter(name=source).exists():
        return error('Please choose one of your income sources')
    if income_date is None:
        return error('Invalid date format')
    if income_date > datetime.date.today():
        return error('Date cannot be in the future')

    income.amount = amount
    income.date = income_date
    income.source = source
    income.description = description
    income.save()
    messages.success(request, 'Income saved successfully')
    return redirect('income')


@login_required(login_url='/authentication/login')
@require_POST
def delete_income(request, id):
    income = get_object_or_404(UserIncome, pk=id, owner=request.user)
    income.delete()
    messages.success(request, 'record removed')
    return redirect('income')


@login_required(login_url='/authentication/login')
def income_summary(request):
    today = timezone.localdate()
    incomes = UserIncome.objects.filter(owner=request.user)

    daily_income = incomes.filter(date=today).aggregate(Sum('amount'))['amount__sum'] or 0
    weekly_income = incomes.filter(
        date__range=[today - timedelta(days=6), today]
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    monthly_income = incomes.filter(
        date__year=today.year, date__month=today.month
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    yearly_income = incomes.filter(date__year=today.year).aggregate(Sum('amount'))['amount__sum'] or 0

    context = {
        'daily_income': daily_income,
        'weekly_income': weekly_income,
        'monthly_income': monthly_income,
        'yearly_income': yearly_income,
    }
    return render(request, 'income/dashboard.html', context)


@login_required(login_url='/authentication/login')
def monthly_income_data(request):
    current_year = timezone.localdate().year
    monthly_income_data = [0] * 12

    monthly_data = (
        UserIncome.objects
        .filter(owner=request.user, date__year=current_year)
        .annotate(month=ExtractMonth('date'))
        .values('month')
        .annotate(total_income=Sum('amount'))
        .order_by('month')
    )
    for item in monthly_data:
        monthly_income_data[item['month'] - 1] = item['total_income']

    return JsonResponse({'monthly_income_data': monthly_income_data})


@login_required(login_url='/authentication/login')
def get_monthly_income(request):
    today = timezone.localdate()
    first_day_of_year = today.replace(month=1, day=1)
    last_day_of_year = today.replace(month=12, day=31)

    monthly_data = [0] * 12
    income_data = UserIncome.objects.filter(
        date__range=(first_day_of_year, last_day_of_year),
        owner=request.user,
    ).values('date', 'amount')

    for entry in income_data:
        month = entry['date'].month - 1
        # Accumulate every entry for the month instead of overwriting it.
        monthly_data[month] += entry['amount']

    return JsonResponse({'monthly_data': monthly_data})


def render_to_pdf(template_path, context_dict):
    template = get_template(template_path)
    html = template.render(context_dict)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)
    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type="application/pdf")
        response["Content-Disposition"] = 'attachment; filename="expense_report.pdf"'
        return response
    return HttpResponse("Error rendering PDF", status=400)


def _range_or_400(params):
    start_date, end_date, error = _parse_date_range(params)
    if error:
        return None, None, HttpResponseBadRequest(error)
    return start_date, end_date, None


def _report_context(request, start_date, end_date):
    incomes = UserIncome.objects.filter(owner=request.user, date__range=[start_date, end_date])
    expenses = Expense.objects.filter(owner=request.user, date__range=[start_date, end_date])
    total_income = incomes.aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    return {
        'incomes': incomes,
        'expenses': expenses,
        'total_income': total_income,
        'total_expense': total_expense,
        'savings': total_income - total_expense,
        'start_date': start_date.isoformat(),
        'end_date': end_date.isoformat(),
        'report_generated': True,
    }


@login_required(login_url='/authentication/login')
def export_pdf(request):
    start_date, end_date, error_response = _range_or_400(request.GET)
    if error_response:
        return error_response
    context = _report_context(request, start_date, end_date)
    return render_to_pdf('income/pdf_template.html', context)


@login_required(login_url='/authentication/login')
def report(request):
    return render(request, 'income/report.html', {'report_generated': False})


@login_required(login_url='/authentication/login')
@require_POST
def generate_report(request):
    start_date, end_date, error = _parse_date_range(request.POST)
    if error:
        messages.error(request, error)
        return redirect('report')
    return render(request, 'income/report.html', _report_context(request, start_date, end_date))


@login_required(login_url='/authentication/login')
def export_csv(request):
    start_date, end_date, error_response = _range_or_400(request.GET)
    if error_response:
        return error_response
    context = _report_context(request, start_date, end_date)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = (
        f'attachment; filename="report_{start_date.isoformat()}_to_{end_date.isoformat()}.csv"'
    )
    writer = csv.writer(response)

    writer.writerow(['Income'])
    writer.writerow(['Date', 'Source', 'Amount'])
    income_total = 0
    for income in context['incomes']:
        writer.writerow([
            income.date,
            _safe_spreadsheet_value(income.source),
            income.amount,
        ])
        income_total += income.amount
    writer.writerow(['', f'Total Income: {income_total}'])

    writer.writerow(['Expenses'])
    writer.writerow(['Date', 'Category', 'Amount'])
    expense_total = 0
    for expense in context['expenses']:
        writer.writerow([
            expense.date,
            _safe_spreadsheet_value(expense.category),
            expense.amount,
        ])
        expense_total += expense.amount
    writer.writerow([])
    writer.writerow(['', f'Total Expenses: {expense_total}'])

    return response


@login_required(login_url='/authentication/login')
def export_xlsx(request):
    start_date, end_date, error_response = _range_or_400(request.GET)
    if error_response:
        return error_response
    context = _report_context(request, start_date, end_date)

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = (
        f'attachment; filename="report_{start_date.isoformat()}_to_{end_date.isoformat()}.xlsx"'
    )

    wb = openpyxl.Workbook()
    ws = wb.active

    ws.append(['Income'])
    ws.append(['Date', 'Source', 'Amount'])
    income_total = 0
    for income in context['incomes']:
        ws.append([
            income.date,
            _safe_spreadsheet_value(income.source),
            income.amount,
        ])
        income_total += income.amount
    ws.append(['', f'Total Income: {income_total}'])

    ws.append(['Expenses'])
    ws.append(['Date', 'Category', 'Amount'])
    expense_total = 0
    for expense in context['expenses']:
        ws.append([
            expense.date,
            _safe_spreadsheet_value(expense.category),
            expense.amount,
        ])
        expense_total += expense.amount
    ws.append([])
    ws.append(['', f'Total Expenses: {expense_total}'])

    wb.save(response)
    return response
