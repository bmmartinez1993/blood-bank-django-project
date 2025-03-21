from django import forms
from .models import BloodRequest, DonorRegistration


class DonorRegistrationForm(forms.ModelForm):
    class Meta:
        model = DonorRegistration
        fields = ['blood_type', 'region', 'subregion']


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ['blood_type', 'quantity', 'region', 'subregion']
