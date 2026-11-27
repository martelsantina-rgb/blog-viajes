from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Post(models.Model):
    """Una publicación del blog: el relato de un viaje."""

    titulo = models.CharField("título", max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    destino = models.CharField(max_length=100, help_text="Ciudad, región o país visitado.")
    resumen = models.CharField(
        max_length=250, help_text="Una o dos frases que se ven en el listado."
    )
    contenido = models.TextField()
    imagen = models.ImageField(upload_to="posts/", blank=True, null=True)
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
    )
    creado = models.DateTimeField("fecha de creación", auto_now_add=True)
    actualizado = models.DateTimeField("última edición", auto_now=True)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "post"
        verbose_name_plural = "posts"

    def __str__(self):
        return self.titulo

    def save(self, *args, **kwargs):
        # Genera un slug único a partir del título la primera vez que se guarda.
        if not self.slug:
            base = slugify(self.titulo) or "post"
            slug = base
            numero = 2
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{numero}"
                numero += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("posts:detalle", kwargs={"slug": self.slug})
