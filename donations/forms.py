from django import forms
from .models import Donation


class DonationForm(forms.ModelForm):

    class Meta:
        model = Donation

        fields = [
            'food_name',
            'quantity',
            'donor_name',
            'contact',
            'pickup_address',
            'donation_date',
            'status'
        ]

        widgets = {
            'donation_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }