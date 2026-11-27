from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class UsuariosTests(TestCase):
    def test_registro_crea_usuario_perfil_e_inicia_sesion(self):
        respuesta = self.client.post(
            reverse("usuarios:registro"),
            {
                "username": "viajera",
                "email": "viajera@ejemplo.com",
                "password1": "Montania-2026!",
                "password2": "Montania-2026!",
            },
            follow=True,
        )
        usuario = User.objects.get(username="viajera")
        self.assertTrue(hasattr(usuario, "perfil"))
        self.assertTrue(respuesta.context["user"].is_authenticated)

    def test_login_y_logout(self):
        User.objects.create_user("ana", password="clave-segura-123")
        self.client.post(reverse("usuarios:login"), {"username": "ana", "password": "clave-segura-123"})
        self.assertIn("_auth_user_id", self.client.session)
        self.client.post(reverse("usuarios:logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_rutas_de_perfil_protegidas(self):
        for nombre in ["usuarios:perfil", "usuarios:editar_perfil", "usuarios:cambiar_password"]:
            ruta = reverse(nombre)
            respuesta = self.client.get(ruta)
            self.assertRedirects(respuesta, f"{reverse('usuarios:login')}?next={ruta}")

    def test_editar_perfil(self):
        usuario = User.objects.create_user("ana", password="clave-segura-123")
        self.client.login(username="ana", password="clave-segura-123")
        self.client.post(
            reverse("usuarios:editar_perfil"),
            {"first_name": "Ana", "last_name": "Pérez", "email": "ana@ejemplo.com", "ciudad": "Córdoba", "biografia": "Hola"},
        )
        usuario.refresh_from_db()
        self.assertEqual(usuario.first_name, "Ana")
        self.assertEqual(usuario.perfil.ciudad, "Córdoba")
