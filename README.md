# 🧭 Bitácora de Viajes

Blog web de relatos de viaje desarrollado con **Django** como proyecto final del curso de Python de Coderhouse.

Cualquier visitante puede leer los posts y buscar destinos. Las personas registradas pueden publicar sus propios viajes con una imagen, editarlos o borrarlos, y tener un perfil con avatar.

---

## Tecnologías

| Tecnología | Uso |
|---|---|
| Python 3.10 o superior | Lenguaje |
| Django 5.2 (LTS) | Framework web |
| SQLite | Base de datos (se crea sola) |
| Pillow | Manejo de imágenes |
| python-decouple | Variables de entorno (`.env`) |
| Bootstrap 5 y Bootstrap Icons | Estilos (incluidos en `static/vendor/`, funcionan sin internet) |

## Funcionalidades

**Posts**
- Listado público con paginación, y detalle de cada post con URL amigable (slug).
- Crear, editar y eliminar posts desde la web, con pantalla de confirmación antes de borrar.
- Imagen opcional en cada post. Si un post no tiene imagen, se muestra una imagen genérica y la página no se rompe.
- Solo el autor (o un superusuario) puede editar o eliminar su post.
- Búsqueda por título, destino o contenido, con aviso cuando no hay resultados.
- Orden por más recientes, más antiguos o título.

**Usuarios**
- Registro, inicio y cierre de sesión.
- Perfil con avatar, ciudad, biografía y listado de mis posts.
- Edición de perfil y cambio de contraseña.

**Seguridad**
- Las rutas para crear, editar y eliminar posts y las de perfil están protegidas en la vista con `LoginRequiredMixin` y `@login_required`. Si un visitante anónimo entra, se lo redirige al login.
- El listado, el detalle, la búsqueda y la página "Acerca de" son públicos.
- La clave secreta y `DEBUG` se leen desde un archivo `.env` que no se sube al repositorio.

**Extras**
- Mensajes de éxito y de error en cada acción.
- Panel de administración de Django para posts y perfiles.
- Comando `cargar_demo` para tener datos de prueba en un minuto.
- Tests automáticos (`python manage.py test`).

---

## Instalación y ejecución local

> Los comandos están pensados para **Windows (PowerShell o CMD)**. En macOS o Linux, usá `python3` en lugar de `python` y la línea de activación indicada.

### 1. Clonar el repositorio

```bash
git clone https://github.com/martelsantina-rgb/blog-viajes.git
cd blog-viajes
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
```

Activarlo:

```bash
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Windows (CMD)
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Si PowerShell no deja activarlo por permisos, ejecutá una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y volvé a intentar.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Copiá el archivo de ejemplo como `.env`:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Abrí `.env` y reemplazá `SECRET_KEY` por una clave propia. Para generar una:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Crear la base de datos (migraciones)

```bash
python manage.py migrate
```

### 6. (Opcional) Cargar datos de ejemplo

```bash
python manage.py cargar_demo
```

Crea el usuario de prueba **`viajera_demo`** con contraseña **`Demo-Viajes-2026`** (es solo para pruebas locales) y 4 posts de viaje. Tres de ellos tienen imagen y uno no tiene, para mostrar que el blog funciona igual sin imagen.

### 7. (Opcional) Crear un superusuario para el panel de administración

```bash
python manage.py createsuperuser
```

Después entrá a http://127.0.0.1:8000/admin/

### 8. Iniciar el servidor

```bash
python manage.py runserver
```

Abrí http://127.0.0.1:8000/ en el navegador.

### Correr los tests

```bash
python manage.py test
```

---

## Cómo probar el proyecto

1. **Como visitante anónimo:** entrá a *Posts*, abrí uno y usá el buscador (por ejemplo "Lisboa" o "Tokio" para ver el aviso de "sin resultados"). Si intentás entrar a `/posts/nuevo/` o `/usuarios/perfil/`, te redirige al login.
2. **Registrate** desde el botón *Registrarse*: quedás con la sesión iniciada.
3. **Creá un post** con imagen desde *Nuevo post*. Después editalo y eliminalo desde su detalle.
4. En el menú de tu usuario: **Mi perfil**, **Editar perfil** (subí un avatar) y **Cambiar contraseña**.
5. **Cerrá sesión** desde el mismo menú.

---

## Estructura del proyecto

```
blog-viajes/
├── config/              # Configuración del proyecto (settings, urls)
├── posts/               # App de posts: modelo, vistas, formularios, tests
│   └── management/commands/cargar_demo.py
├── usuarios/            # App de usuarios: perfil, registro, login, tests
├── templates/           # Templates HTML (base.html y uno por pantalla)
├── static/              # CSS, JavaScript, imágenes del sitio y Bootstrap (vendor/)
├── media/               # Imágenes subidas (se crea sola, no se sube a GitHub)
├── .env.example         # Variables de entorno necesarias, sin valores reales
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Archivos que no están en el repositorio

Para que el repositorio quede limpio, `.gitignore` excluye:

- `venv/`, `__pycache__/` y archivos `.pyc`
- `.env`, que tiene la clave secreta real
- `db.sqlite3`: la base se crea desde cero con `python manage.py migrate`
- `media/`: las imágenes de ejemplo se generan con `python manage.py cargar_demo`
- Configuración local de editores y archivos del sistema operativo

Con los pasos 1 a 8 de arriba, el proyecto se puede reconstruir y probar completo desde cero.

---

## Autora

**Santina** — Proyecto final del curso de Python (Coderhouse), 2026.

- GitHub: [@martelsantina-rgb](https://github.com/martelsantina-rgb)
