from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Perfil(models.Model):
    """Datos extra de cada usuario: avatar, biografía y ciudad."""

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="perfil"
    )
    avatar = models.ImageField(upload_to="avatares/", blank=True, null=True)
    biografia = models.TextField("biografía", max_length=500, blank=True)
    ciudad = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = "perfil"
        verbose_name_plural = "perfiles"

    def __str__(self):
        return f"Perfil de {self.usuario.username}"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def crear_perfil(sender, instance, created, **kwargs):
    """Crea el perfil automáticamente cuando se registra un usuario nuevo."""
    if created:
        Perfil.objects.create(usuario=instance)
