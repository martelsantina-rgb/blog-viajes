from django.urls import path

from . import views

app_name = "posts"

urlpatterns = [
    path("", views.InicioView.as_view(), name="inicio"),
    path("acerca/", views.AcercaView.as_view(), name="acerca"),
    path("posts/", views.PostListView.as_view(), name="lista"),
    path("posts/nuevo/", views.PostCreateView.as_view(), name="crear"),
    path("posts/<slug:slug>/", views.PostDetailView.as_view(), name="detalle"),
    path("posts/<slug:slug>/editar/", views.PostUpdateView.as_view(), name="editar"),
    path("posts/<slug:slug>/eliminar/", views.PostDeleteView.as_view(), name="eliminar"),
]
