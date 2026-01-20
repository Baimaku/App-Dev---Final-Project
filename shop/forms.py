from django import forms
from .models import Guitar
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class GuitarForm(forms.ModelForm):
    class Meta:
        model = Guitar
        fields = '__all__'


class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'})
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password'})
    )

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # REMOVE HELP TEXTS
        for field in self.fields.values():
            field.help_text = None