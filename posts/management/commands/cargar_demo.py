"""
Carga datos de ejemplo para probar el blog desde cero.

Uso:
    python manage.py cargar_demo

Crea un usuario de prueba y algunos posts de viajes ficticios.
Las imágenes se generan con Pillow, así no hace falta subir la carpeta media/.
"""

from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from posts.models import Post

USUARIO_DEMO = "viajera_demo"
PASSWORD_DEMO = "Demo-Viajes-2026"  # solo para pruebas locales

POSTS_DEMO = [
    {
        "titulo": "Quebrada de Humahuaca en cinco días",
        "destino": "Jujuy, Argentina",
        "resumen": "Cerros de colores, pueblos de adobe y empanadas en cada parada.",
        "contenido": (
            "Arrancamos en Purmamarca para ver el Cerro de los Siete Colores con la primera luz.\n\n"
            "Después seguimos a Tilcara, Uquía y Humahuaca. El consejo más importante: "
            "subir despacio para acostumbrarse a la altura y llevar abrigo aunque haga sol."
        ),
        "colores": ((196, 90, 60), (244, 184, 96)),
        "con_imagen": True,
    },
    {
        "titulo": "Un fin de semana largo en Montevideo",
        "destino": "Montevideo, Uruguay",
        "resumen": "La rambla, el Mercado del Puerto y la Ciudad Vieja caminando.",
        "contenido": (
            "Cruzamos en barco y en dos horas y media estábamos caminando por la Ciudad Vieja.\n\n"
            "La rambla al atardecer es imperdible. Para comer, el Mercado del Puerto."
        ),
        "colores": ((31, 78, 95), (120, 190, 210)),
        "con_imagen": True,
    },
    {
        "titulo": "Lisboa con poco presupuesto",
        "destino": "Lisboa, Portugal",
        "resumen": "Tranvías, miradores gratuitos y pastéis de nata.",
        "contenido": (
            "Lisboa se recorre a pie, aunque las subidas cansan. El tranvía 28 conviene tomarlo "
            "temprano para evitar las filas.\n\nLos miradores son gratis y tienen las mejores vistas."
        ),
        "colores": ((240, 200, 80), (60, 120, 170)),
        "con_imagen": True,
    },
    {
        "titulo": "Bariloche en invierno: qué llevar",
        "destino": "Bariloche, Argentina",
        "resumen": "Lista práctica para no pasar frío en la nieve.",
        "contenido": (
            "Ropa en capas, guantes impermeables y protector solar: la nieve refleja mucho el sol.\n\n"
            "Este post no tiene imagen a propósito, para mostrar que el blog funciona igual."
        ),
        "colores": None,
        "con_imagen": False,
    },
]


def generar_imagen(colores, texto):
    """Crea una imagen JPG con un degradé y el nombre del destino."""
    ancho, alto = 1200, 675
    inicio, fin = colores
    imagen = Image.new("RGB", (ancho, alto))
    dibujo = ImageDraw.Draw(imagen)
    for y in range(alto):
        t = y / alto
        color = tuple(int(inicio[i] + (fin[i] - inicio[i]) * t) for i in range(3))
        dibujo.line([(0, y), (ancho, y)], fill=color)
    dibujo.polygon([(0, alto), (400, 330), (700, 560), (950, 380), (ancho, alto)], fill=(30, 40, 50))
    dibujo.text((60, 60), texto, fill=(255, 255, 255), font_size=64)
    buffer = BytesIO()
    imagen.save(buffer, format="JPEG", quality=85)
    return ContentFile(buffer.getvalue())


class Command(BaseCommand):
    help = "Crea un usuario de prueba y posts de viajes de ejemplo."

    def handle(self, *args, **options):
        usuario, creado = User.objects.get_or_create(
            username=USUARIO_DEMO,
            defaults={"email": "viajera_demo@ejemplo.com", "first_name": "Viajera", "last_name": "Demo"},
        )
        if creado:
            usuario.set_password(PASSWORD_DEMO)
            usuario.save()
            usuario.perfil.ciudad = "Córdoba"
            usuario.perfil.biografia = "Usuario de prueba creado con el comando cargar_demo."
            usuario.perfil.save()
            self.stdout.write(f"Usuario creado: {USUARIO_DEMO} / {PASSWORD_DEMO}")

        nuevos = 0
        for datos in POSTS_DEMO:
            if Post.objects.filter(titulo=datos["titulo"]).exists():
                continue
            post = Post(
                titulo=datos["titulo"],
                destino=datos["destino"],
                resumen=datos["resumen"],
                contenido=datos["contenido"],
                autor=usuario,
            )
            if datos["con_imagen"]:
                destino_corto = datos["destino"].split(",")[0]
                nombre = f"demo-{destino_corto.lower().replace(' ', '-')}.jpg"
                post.imagen.save(nombre, generar_imagen(datos["colores"], destino_corto), save=False)
            post.save()
            nuevos += 1

        self.stdout.write(self.style.SUCCESS(f"Listo: se crearon {nuevos} posts de ejemplo."))
