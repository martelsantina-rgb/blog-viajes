from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["titulo", "destino", "contenido", "imagen"]

        labels = {
            "titulo": "Título",
            "destino": "Destino",
            "contenido": "Contenido",
            "imagen": "Imagen",
        }

        widgets = {
            "titulo": forms.TextInput(attrs={
                "placeholder": "Escribí el título del post",
            }),
            "destino": forms.TextInput(attrs={
                "placeholder": "Ciudad o país",
            }),
            "contenido": forms.Textarea(attrs={
                "placeholder": "Contá tu viaje",
                "rows": 8,
            }),
        }
