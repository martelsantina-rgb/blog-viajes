import shutil
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Post

# GIF de 1x1 píxel para probar la subida de imágenes
GIF_MINIMO = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04"
    b"\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)

MEDIA_TEMPORAL = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=MEDIA_TEMPORAL)
class PostTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(MEDIA_TEMPORAL, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.autora = User.objects.create_user("ana", password="clave-segura-123")
        self.otro = User.objects.create_user("beto", password="clave-segura-123")
        self.post = Post.objects.create(
            titulo="Una semana en Mendoza",
            destino="Mendoza",
            resumen="Vinos y montaña",
            contenido="Texto del viaje",
            autor=self.autora,
        )

    # --- Visitante anónimo ---------------------------------------------
    def test_anonimo_ve_listado_y_detalle(self):
        self.assertEqual(self.client.get(reverse("posts:lista")).status_code, 200)
        respuesta = self.client.get(self.post.get_absolute_url())
        self.assertContains(respuesta, "Una semana en Mendoza")
        self.assertContains(respuesta, "sin-imagen.svg")  # el template resiste sin imagen

    def test_anonimo_es_redirigido_al_login(self):
        rutas = [
            reverse("posts:crear"),
            reverse("posts:editar", args=[self.post.slug]),
            reverse("posts:eliminar", args=[self.post.slug]),
        ]
        for ruta in rutas:
            respuesta = self.client.get(ruta)
            self.assertRedirects(respuesta, f"{reverse('usuarios:login')}?next={ruta}")

    # --- Usuario registrado ---------------------------------------------
    def test_crear_post_con_imagen(self):
        self.client.login(username="ana", password="clave-segura-123")
        imagen = SimpleUploadedFile("foto.gif", GIF_MINIMO, content_type="image/gif")
        respuesta = self.client.post(
            reverse("posts:crear"),
            {
                "titulo": "Glaciar Perito Moreno",
                "destino": "El Calafate",
                "resumen": "Hielo azul",
                "contenido": "Relato",
                "imagen": imagen,
            },
        )
        nuevo = Post.objects.get(titulo="Glaciar Perito Moreno")
        self.assertRedirects(respuesta, nuevo.get_absolute_url())
        self.assertTrue(nuevo.imagen.name.startswith("posts/"))
        self.assertEqual(nuevo.autor, self.autora)

    def test_autora_edita_y_elimina(self):
        self.client.login(username="ana", password="clave-segura-123")
        self.client.post(
            reverse("posts:editar", args=[self.post.slug]),
            {"titulo": "Diez días en Mendoza", "destino": "Mendoza", "resumen": "r", "contenido": "c"},
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.titulo, "Diez días en Mendoza")

        self.client.post(reverse("posts:eliminar", args=[self.post.slug]))
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())

    def test_otro_usuario_no_puede_editar_ni_eliminar(self):
        self.client.login(username="beto", password="clave-segura-123")
        self.assertEqual(self.client.get(reverse("posts:editar", args=[self.post.slug])).status_code, 403)
        self.assertEqual(self.client.post(reverse("posts:eliminar", args=[self.post.slug])).status_code, 403)

    def test_busqueda(self):
        respuesta = self.client.get(reverse("posts:lista"), {"q": "mendoza"})
        self.assertContains(respuesta, "Una semana en Mendoza")
        respuesta = self.client.get(reverse("posts:lista"), {"q": "tokio"})
        self.assertContains(respuesta, "No se encontraron posts")

    def test_slug_unico(self):
        repetido = Post.objects.create(
            titulo="Una semana en Mendoza", destino="Mendoza", resumen="r", contenido="c", autor=self.otro
        )
        self.assertEqual(repetido.slug, "una-semana-en-mendoza-2")
