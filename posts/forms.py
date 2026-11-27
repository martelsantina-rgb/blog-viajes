from django import forms

from .models import Post

TAMANIO_MAXIMO_IMAGEN = 5 * 1024 * 1024  # 5 MB


class PostForm(forms.ModelForm):
    """Formulario para crear y editar posts desde la web."""

    class Meta:
        model = Post
        fields = ["titulo", "destino", "resumen", "contenido", "imagen"]
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "destino": forms.TextInput(attrs={"class": "form-control"}),
            "resumen": forms.TextInput(attrs={"class": "form-control"}),
            "contenido": forms.Textarea(attrs={"class": "form-control", "rows": 10}),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data["titulo"].strip()
        if len(titulo) < 5:
            raise forms.ValidationError("El título debe tener al menos 5 caracteres.")
        return titulo

    def clean_imagen(self):
        imagen = self.cleaned_data.get("imagen")
        if imagen and hasattr(imagen, "size") and imagen.size > TAMANIO_MAXIMO_IMAGEN:
            raise forms.ValidationError("La imagen no puede pesar más de 5 MB.")
        return imagen
