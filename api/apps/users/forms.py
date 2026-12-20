from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")


class AdminCreationForm(RegistrationForm):
    class Meta(RegistrationForm.Meta):
        fields = ("username", "email")
