from django.urls import path

from . import views

app_name = "usuarios"

urlpatterns = [
    path("registro/", views.RegistroView.as_view(), name="registro"),
    path("login/", views.IngresarView.as_view(), name="login"),
    path("logout/", views.SalirView.as_view(), name="logout"),
    path("perfil/", views.PerfilView.as_view(), name="perfil"),
    path("perfil/editar/", views.editar_perfil, name="editar_perfil"),
    path("perfil/password/", views.CambiarPasswordView.as_view(), name="cambiar_password"),
]
