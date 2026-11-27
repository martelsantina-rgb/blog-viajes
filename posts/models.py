from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    destino = models.CharField(max_length=100)
    contenido = models.TextField()
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True, null=True)
    imagen = models.ImageField(upload_to="posts/", null=True, blank=True)

    class Meta:
        ordering = ["-fecha_creacion"]

    def save(self, *args, **kwargs):
        if not self.slug:
            slug = slugify(self.titulo)
            numero = 1
            # si ya existe un post con el mismo slug, le agrega un número
            while Post.objects.filter(slug=slug).exists():
                numero += 1
                slug = f"{slugify(self.titulo)}-{numero}"
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo
