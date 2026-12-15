from decimal import Decimal

from django import forms

from .models import Goal


class GoalForm(forms.ModelForm):
    amount_to_save = forms.DecimalField(
        min_value=Decimal('0.01'),
        max_value=Decimal('99999999.99'),
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'}),
    )

    class Meta:
        model = Goal
        fields = ['name', 'start_date', 'end_date', 'amount_to_save']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_name(self):
        name = (self.cleaned_data.get('name') or '').strip()
        if not name:
            raise forms.ValidationError('Goal name is required.')
        return name

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        if start_date and end_date and end_date <= start_date:
            self.add_error('end_date', 'End date must be after the start date.')
        return cleaned_data


class AddAmountForm(forms.Form):
    additional_amount = forms.DecimalField(
        label='Additional Amount to Save',
        min_value=Decimal('0.01'),
        max_value=Decimal('9999999'),
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01'}),
    )
