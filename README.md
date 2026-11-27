# Bitácora de Viajes

Blog de viajes hecho con Django para la entrega final del curso de Python de Coderhouse.

Los visitantes pueden leer y buscar posts. Los usuarios registrados pueden publicar sus viajes con una imagen, editarlos, eliminarlos y tener un perfil con avatar.

## Tecnologías

- Python 3
- Django 5.2
- SQLite
- Pillow (imágenes)
- python-decouple (variables de entorno)
- Bootstrap 5 (por CDN)

## Funcionalidades

- Listado de posts y detalle de cada post con URL por slug.
- Crear, editar y eliminar posts desde la web, con imagen opcional. Si un post no tiene imagen se muestra una imagen por defecto.
- Solo el autor de un post puede editarlo o eliminarlo.
- Búsqueda por título, destino o contenido.
- Registro, login y logout de usuarios.
- Perfil de usuario con avatar, biografía y sitio web.
- Edición de perfil y cambio de contraseña.
- Las rutas para crear, editar y eliminar posts y las del perfil están protegidas con `@login_required`. El listado y el detalle se pueden ver sin iniciar sesión.
- Mensajes de confirmación al crear, editar y eliminar.
- Panel de administración para posts y perfiles.

## Instalación

1. Clonar el repositorio:

```
git clone https://github.com/martelsantina-rgb/blog-viajes.git
cd blog-viajes
```

2. Crear el entorno virtual:

```
python -m venv venv
```

3. Activar el entorno virtual:

```
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Windows (CMD)
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

4. Instalar las dependencias:

```
pip install -r requirements.txt
```

5. Crear el archivo `.env` a partir del ejemplo:

```
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Dentro de `.env` se puede cambiar `SECRET_KEY` por cualquier clave propia.

6. Aplicar las migraciones:

```
python manage.py migrate
```

7. (Opcional) Crear un superusuario para entrar al panel de administración:

```
python manage.py createsuperuser
```

8. Iniciar el servidor:

```
python manage.py runserver
```

Abrir http://127.0.0.1:8000/ en el navegador. El admin está en http://127.0.0.1:8000/admin/

## Cómo probarlo

El repositorio no incluye la base de datos ni la carpeta `media`, así que el blog arranca vacío.

1. Registrarse desde "Registrarse" y después iniciar sesión.
2. Crear un post desde "Nuevo post", con o sin imagen.
3. Editar o eliminar el post desde su detalle.
4. Entrar a "Hola, usuario" para ver el perfil, editarlo y cambiar la contraseña.
5. Cerrar sesión y probar entrar a `/posts/crear/`: redirige al login.

## Estructura

```
blog-viajes/
├── config/        configuración del proyecto
├── posts/         app de posts (modelo, vistas, formularios, templates y static)
├── accounts/      app de usuarios (registro, perfil, login)
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

No se suben al repositorio `venv/`, `.env`, `db.sqlite3`, `media/` ni `__pycache__/` (ver `.gitignore`).

## Autora

Santina - [@martelsantina-rgb](https://github.com/martelsantina-rgb)
