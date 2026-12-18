from django import forms


class LoginForm(forms.Form):
    phone_or_email = forms.CharField(max_length=30)
    password = forms.CharField(max_length=120, widget=forms.PasswordInput())