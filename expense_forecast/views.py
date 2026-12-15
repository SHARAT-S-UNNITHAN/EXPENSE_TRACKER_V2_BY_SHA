import base64
import io
import logging

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render
from django.utils.timezone import now
from statsmodels.tsa.arima.model import ARIMA

from expenses.models import Expense

logger = logging.getLogger(__name__)

MIN_FORECAST_POINTS = 10
MAX_HISTORY_POINTS = 60
FORECAST_STEPS = 30


def _forecast_context(expenses):
    raw = pd.DataFrame({
        'Date': pd.to_datetime([expense.date for expense in expenses]),
        'Expenses': [float(expense.amount) for expense in expenses],
        'Category': [expense.category for expense in expenses],
    })

    # ARIMA needs an evenly spaced series: aggregate multiple expenses on the
    # same day and fill days without spending with zeros up to today.
    daily = raw.groupby('Date')['Expenses'].sum().sort_index()
    current_date = now().date()
    today = pd.Timestamp(current_date)
    full_index = pd.date_range(start=daily.index[0], end=max(today, daily.index[-1]), freq='D')
    daily = daily.reindex(full_index, fill_value=0.0)

    model = ARIMA(daily.values, order=(5, 1, 0))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=FORECAST_STEPS)
    forecast_index = pd.date_range(
        start=today + pd.DateOffset(days=1), periods=FORECAST_STEPS, freq='D'
    )
    forecast_values = np.asarray(forecast, dtype=float)

    forecast_data = pd.DataFrame({
        'Date': forecast_index,
        'Forecasted_Expenses': forecast_values,
    })
    forecast_data_list = forecast_data.reset_index(drop=True).to_dict(orient='records')

    # Render the chart in memory so one user's forecast is never written to a
    # shared static file that other visitors could download.
    figure, axes = plt.subplots(figsize=(10, 6))
    try:
        axes.plot(daily.index, daily.values, label='Previous Expenses')
        axes.plot(forecast_index, forecast_values, label='Forecasted Expenses', color='red')
        axes.set_xlabel('Date')
        axes.set_ylabel('Expenses')
        axes.set_title('Expense Forecast for Next 30 Days')
        axes.legend()
        figure.autofmt_xdate()
        buffer = io.BytesIO()
        figure.savefig(buffer, format='png', bbox_inches='tight')
        plot_data = base64.b64encode(buffer.getvalue()).decode('ascii')
    finally:
        plt.close(figure)

    return {
        'forecast_data': forecast_data_list,
        'total_forecasted_expenses': float(np.sum(forecast_values)),
        'category_forecasts': raw.groupby('Category')['Expenses'].sum().to_dict(),
        'plot_data': plot_data,
    }


@login_required(login_url='/authentication/login')
def forecast(request):
    daily_rows = list(
        Expense.objects.filter(owner=request.user)
        .values('date')
        .annotate(total=Sum('amount'))
        .order_by('-date')[:MAX_HISTORY_POINTS]
    )
    if len(daily_rows) < MIN_FORECAST_POINTS:
        messages.error(
            request,
            "Not enough expenses to make a forecast. Add expenses on at least "
            f"{MIN_FORECAST_POINTS} different days first.",
        )
        return render(request, 'expense_forecast/index.html')

    expenses = list(
        Expense.objects.filter(owner=request.user)
        .select_related()
        .order_by('date')
        .only('date', 'amount', 'category')
    )
    # Keep only the most recent MAX_HISTORY_POINTS days in the model.
    cutoff = daily_rows[-1]['date']
    expenses = [expense for expense in expenses if expense.date >= cutoff]

    try:
        context = _forecast_context(expenses)
    except Exception:
        logger.exception('Expense forecast failed')
        messages.error(request, "We could not generate a forecast right now. Please try again later.")
        return render(request, 'expense_forecast/index.html')

    return render(request, 'expense_forecast/index.html', context)
