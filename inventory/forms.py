from django import forms
from .models import FoodItem

class FoodItemForm(forms.ModelForm):

    class Meta:
        model = FoodItem
        fields = [
            'name',
            'category',
            'quantity',
            'purchase_date',
            'expiry_date',
            'description'
        ]

        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }