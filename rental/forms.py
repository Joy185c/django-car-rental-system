from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.utils import timezone
from .models import Booking, Car

class RegisterForm(forms.Form):
    full_name = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'name@example.com'}))
    phone_number = forms.CharField(max_length=20, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '01XXXXXXXXX'}))
    password = forms.CharField(min_length=8, widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'At least 8 characters'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Repeat your password'}))

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password') and cleaned.get('confirm_password') and cleaned['password'] != cleaned['confirm_password']:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned

class StyledLoginForm(AuthenticationForm):
    username = forms.CharField(label='Email or username', widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Email or username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['customer_name', 'phone_number', 'email', 'car', 'pickup_location', 'destination',
                  'pickup_date', 'return_date', 'pickup_time', 'passengers', 'additional_message']
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'car': forms.Select(attrs={'class': 'form-select', 'id': 'id_car'}),
            'pickup_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Pickup location'}),
            'destination': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your destination'}),
            'pickup_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'return_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'pickup_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'passengers': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '12'}),
            'additional_message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Anything else we should know?'}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        self.fields['car'].queryset = Car.objects.filter(is_available=True)
        self.fields['car'].label = 'Select car'

    def clean(self):
        cleaned = super().clean()
        pickup = cleaned.get('pickup_date')
        returned = cleaned.get('return_date')
        if pickup and pickup < timezone.localdate():
            self.add_error('pickup_date', 'Pickup date cannot be in the past.')
        if pickup and returned and returned <= pickup:
            self.add_error('return_date', 'Return date must be after pickup date.')
        if cleaned.get('passengers') and cleaned['passengers'] > 12:
            self.add_error('passengers', 'Maximum 12 passengers for this booking form.')
        return cleaned
