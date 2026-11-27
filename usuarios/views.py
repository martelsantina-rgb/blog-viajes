from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from .forms import CambiarPasswordForm, LoginForm, PerfilForm, RegistroForm, UsuarioForm
from .models import Perfil


class RegistroView(CreateView):
    """Alta de usuario nuevo. Al registrarse queda con la sesión iniciada."""

    form_class = RegistroForm
    template_name = "usuarios/registro.html"
    success_url = reverse_lazy("posts:lista")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("posts:lista")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        respuesta = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, f"¡Bienvenida/o, {self.object.username}! Tu cuenta fue creada.")
        return respuesta


class IngresarView(LoginView):
    form_class = LoginForm
    template_name = "usuarios/login.html"
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, f"Hola, {form.get_user().username}. Iniciaste sesión.")
        return super().form_valid(form)


class SalirView(LogoutView):
    """Cierra la sesión (Django exige que sea por POST)."""

    def post(self, request, *args, **kwargs):
        messages.info(request, "Cerraste sesión. ¡Hasta la próxima!")
        return super().post(request, *args, **kwargs)


class PerfilView(LoginRequiredMixin, TemplateView):
    """Perfil del usuario logueado con sus datos y sus posts."""

    template_name = "usuarios/perfil.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        usuario = self.request.user
        context["perfil"], _ = Perfil.objects.get_or_create(usuario=usuario)
        context["mis_posts"] = usuario.posts.all()
        return context


@login_required
def editar_perfil(request):
    """Edita los datos del usuario y su perfil (incluido el avatar)."""
    perfil, _ = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == "POST":
        usuario_form = UsuarioForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if usuario_form.is_valid() and perfil_form.is_valid():
            usuario_form.save()
            perfil_form.save()
            messages.success(request, "Tu perfil se actualizó.")
            return redirect("usuarios:perfil")
        messages.error(request, "Revisá los errores del formulario.")
    else:
        usuario_form = UsuarioForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)

    return render(
        request,
        "usuarios/editar_perfil.html",
        {"usuario_form": usuario_form, "perfil_form": perfil_form},
    )


class CambiarPasswordView(LoginRequiredMixin, PasswordChangeView):
    form_class = CambiarPasswordForm
    template_name = "usuarios/cambiar_password.html"
    success_url = reverse_lazy("usuarios:perfil")

    def form_valid(self, form):
        messages.success(self.request, "Tu contraseña se cambió correctamente.")
        return super().form_valid(form)
