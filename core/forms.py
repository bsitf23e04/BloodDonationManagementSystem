from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import BloodRequest, BloodStock, DonationHistory, Donor, Patient


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = 'form-select' if getattr(field.widget, 'input_type', '') == 'select' else 'form-control'
            if isinstance(field.widget, forms.CheckboxInput):
                css_class = 'form-check-input'
            field.widget.attrs.setdefault('class', css_class)


class DonorRegistrationForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class DonorProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Donor
        fields = [
            'full_name',
            'blood_group',
            'age',
            'gender',
            'phone',
            'city',
            'address',
            'last_donation_date',
            'is_available',
        ]
        widgets = {
            'last_donation_date': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class PatientRegistrationForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class PatientProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['full_name', 'age', 'gender', 'phone', 'city', 'address']
        widgets = {'address': forms.Textarea(attrs={'rows': 3})}


class BloodRequestForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = [
            'required_blood_group',
            'quantity',
            'hospital',
            'hospital_name',
            'city',
            'emergency_level',
            'notes',
        ]
        widgets = {'notes': forms.Textarea(attrs={'rows': 3})}


class BloodStockForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = BloodStock
        fields = ['blood_group', 'units_available']


class DonationHistoryForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = DonationHistory
        fields = ['donor', 'blood_group', 'quantity', 'donation_date', 'hospital', 'notes']
        widgets = {
            'donation_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
