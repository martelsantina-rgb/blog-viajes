from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "destino", "autor", "creado")
    list_filter = ("creado", "autor")
    search_fields = ("titulo", "destino", "contenido")
    prepopulated_fields = {"slug": ("titulo",)}
    date_hierarchy = "creado"
