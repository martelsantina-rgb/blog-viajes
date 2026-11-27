from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Perfil


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        labels = {
            "first_name": "Nombre",
            "last_name": "Apellido",
            "email": "Email",
        }


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ["avatar", "biografia", "link_web"]
        labels = {
            "avatar": "Avatar",
            "biografia": "Biografía",
            "link_web": "Sitio web",
        }
        widgets = {
            "biografia": forms.Textarea(attrs={"rows": 4}),
        }
