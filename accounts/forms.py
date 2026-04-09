from django import forms
from .models import CustomUser

class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ['full_name', 'email', 'password']

    def clean_full_name(self):
        name = self.cleaned_data['full_name']
        if not name:
            raise forms.ValidationError("Ism bo‘sh bo‘lmasligi kerak")
        return name

    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError("Email @gmail.com bilan tugashi kerak")
        return email

    def clean_password(self):
        password = self.cleaned_data['password']
        if password.isdigit():
            raise forms.ValidationError("Parol faqat raqamlardan iborat bo‘lmasin")
        return password