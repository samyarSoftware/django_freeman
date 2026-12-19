from django import forms
from django.contrib.auth import get_user_model


class RegisterForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = get_user_model()
        fields = ['first_name', 'last_name', 'phone', 'email', 'password']

    def clean_email(self):
        email = self.cleaned_data['email']
        if get_user_model().objects.filter(email=email).exists():
            raise forms.ValidationError('این ایمیل قبلا وجود داشته است')
        return email

    def clean_confirm_password(self):
        if self.cleaned_data['password'] == self.cleaned_data['confirm_password']:
            return self.cleaned_data['password']
        raise forms.ValidationError('رمز عبور همخوانی ندارد')



class LoginForm(forms.Form):
    phone_or_email = forms.CharField(max_length=30)
    password = forms.CharField(max_length=120, widget=forms.PasswordInput())