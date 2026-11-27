from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from posts.models import Post

from .forms import PerfilForm, RegistroUsuarioForm, UserForm
from .models import Perfil


def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user=user)
            messages.success(request, "Tu cuenta fue creada. Ya podés iniciar sesión.")
            return redirect("login")
    else:
        form = RegistroUsuarioForm()

    return render(request, "accounts/registro.html", {"form": form})


@login_required
def perfil(request):
    perfil, creado = Perfil.objects.get_or_create(user=request.user)
    mis_posts = Post.objects.filter(autor=request.user)
    return render(request, "accounts/perfil.html", {
        "perfil": perfil,
        "mis_posts": mis_posts,
    })


@login_required
def editar_perfil(request):
    perfil, creado = Perfil.objects.get_or_create(user=request.user)

    if request.method == "POST":
        user_form = UserForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)

        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, "Tu perfil fue actualizado.")
            return redirect("perfil")
    else:
        user_form = UserForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)

    return render(request, "accounts/editar_perfil.html", {
        "user_form": user_form,
        "perfil_form": perfil_form,
    })
