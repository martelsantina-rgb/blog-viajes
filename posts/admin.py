from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "destino", "autor", "fecha_creacion")
    search_fields = ("titulo", "destino", "contenido")
    list_filter = ("fecha_creacion",)
