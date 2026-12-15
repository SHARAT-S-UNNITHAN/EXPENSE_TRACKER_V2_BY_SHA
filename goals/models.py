from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Goal(models.Model):
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(to=User, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    amount_to_save = models.DecimalField(max_digits=10, decimal_places=2)
    current_saved_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def calculate_progress(self):
        amount_to_save = self.amount_to_save or 0
        current_saved = self.current_saved_amount or 0

        if amount_to_save > 0:
            saved_percentage = (current_saved / amount_to_save) * 100
        else:
            saved_percentage = 0
        # Keep the value safe for CSS widths and progress-bar aria attributes.
        saved_percentage = max(0, min(100, saved_percentage))

        days_remaining = (self.end_date - timezone.now().date()).days
        remaining = max(amount_to_save - current_saved, 0)
        if days_remaining > 0:
            daily_savings_required = remaining / days_remaining
        else:
            daily_savings_required = 0

        return {
            "saved_percentage": round(saved_percentage, 2),
            "daily_savings_required": round(daily_savings_required, 2),
        }
