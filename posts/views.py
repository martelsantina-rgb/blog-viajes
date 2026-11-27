from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from .forms import PostForm
from .models import Post


class InicioView(TemplateView):
    """Página de inicio con los últimos posts."""

    template_name = "posts/inicio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["ultimos_posts"] = Post.objects.select_related("autor")[:3]
        return context


class AcercaView(TemplateView):
    template_name = "posts/acerca.html"


class PostListView(ListView):
    """Listado público de posts (visible para visitantes anónimos)."""

    model = Post
    template_name = "posts/post_lista.html"
    context_object_name = "posts"
    paginate_by = 6

    def get_queryset(self):
        posts = Post.objects.select_related("autor")
        busqueda = self.request.GET.get("q", "").strip()
        if busqueda:
            posts = posts.filter(
                Q(titulo__icontains=busqueda)
                | Q(contenido__icontains=busqueda)
                | Q(destino__icontains=busqueda)
            )
        orden = self.request.GET.get("orden")
        if orden == "antiguos":
            posts = posts.order_by("creado")
        elif orden == "titulo":
            posts = posts.order_by("titulo")
        return posts

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["busqueda"] = self.request.GET.get("q", "").strip()
        context["orden"] = self.request.GET.get("orden", "")
        return context


class PostDetailView(DetailView):
    """Detalle público de un post, buscado por su slug."""

    model = Post
    template_name = "posts/post_detalle.html"
    context_object_name = "post"


class EsAutorMixin(UserPassesTestMixin):
    """Solo el autor del post (o un superusuario) puede editarlo o borrarlo."""

    def test_func(self):
        post = self.get_object()
        usuario = self.request.user
        return usuario == post.autor or usuario.is_superuser


class PostCreateView(LoginRequiredMixin, CreateView):
    """Crear un post: requiere sesión iniciada."""

    model = Post
    form_class = PostForm
    template_name = "posts/post_form.html"

    def form_valid(self, form):
        form.instance.autor = self.request.user
        messages.success(self.request, "¡Tu post se publicó correctamente!")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Revisá los errores del formulario.")
        return super().form_invalid(form)


class PostUpdateView(LoginRequiredMixin, EsAutorMixin, UpdateView):
    """Editar un post: requiere sesión y ser el autor."""

    model = Post
    form_class = PostForm
    template_name = "posts/post_form.html"

    def form_valid(self, form):
        messages.success(self.request, "Los cambios se guardaron.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Revisá los errores del formulario.")
        return super().form_invalid(form)


class PostDeleteView(LoginRequiredMixin, EsAutorMixin, DeleteView):
    """Eliminar un post con pantalla de confirmación."""

    model = Post
    template_name = "posts/post_confirmar_borrado.html"
    success_url = reverse_lazy("posts:lista")

    def form_valid(self, form):
        messages.success(self.request, f"Se eliminó el post «{self.object.titulo}».")
        return super().form_valid(form)
