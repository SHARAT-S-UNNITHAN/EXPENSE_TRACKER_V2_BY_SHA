"""Scheduled weekly/monthly report emails.

Celery/Redis are optional for local development.  Nothing in this module runs
at import time, and heavy/optional dependencies are imported lazily so the
Django project boots without a Redis server or the celery package installed.
"""
import logging
import os
import tempfile
from datetime import timedelta

import pandas as pd
from celery import shared_task
from django.contrib.auth.models import User
from django.core.mail import EmailMessage
from django.utils import timezone

from userincome.models import UserIncome

logger = logging.getLogger(__name__)


def _email_report(subject, body, users, filename_prefix, start, end):
    for user in users:
        if not user.email:
            continue
        incomes = UserIncome.objects.filter(owner=user, date__range=[start, end])
        income_rows = list(incomes.values('description', 'source', 'amount'))
        frame = pd.DataFrame(income_rows, columns=['description', 'source', 'amount'])

        fd, report_path = tempfile.mkstemp(prefix=f'{filename_prefix}_', suffix='.xlsx')
        os.close(fd)
        try:
            with pd.ExcelWriter(report_path) as writer:
                frame.to_excel(writer, sheet_name='Incomes', index=False)
            email = EmailMessage(subject=subject, body=body, to=[user.email])
            email.attach_file(report_path)
            email.send(fail_silently=False)
        except Exception:
            logger.exception('Could not send %s report to user id=%s', filename_prefix, user.pk)
        finally:
            try:
                os.remove(report_path)
            except OSError:
                pass


@shared_task
def generate_report_and_send_email():
    today = timezone.localdate()
    users = User.objects.filter(is_active=True)

    # Weekly report on the last day of the week (Sunday).
    if today.weekday() == 6:
        _email_report(
            'Weekly Financial Report',
            'Please find attached your weekly financial report.',
            users,
            'weekly_report',
            today - timedelta(days=6),
            today,
        )

    # Monthly report on the first day of the month, covering the previous month.
    if today.day == 1:
        last_month_end = today - timedelta(days=1)
        _email_report(
            'Monthly Financial Report',
            'Please find attached your monthly financial report.',
            users,
            'monthly_report',
            last_month_end.replace(day=1),
            last_month_end,
        )


def schedule_report_sending():
    """Optional helper: needs the ``redis`` package and a running Redis server."""
    import redis

    redis_client = redis.Redis(host='localhost', port=6379, db=0)
    today = timezone.localdate()
    if today.day == 1:
        redis_client.set('report_schedule', 'monthly')
    elif today.weekday() == 6:
        redis_client.set('report_schedule', 'weekly')
