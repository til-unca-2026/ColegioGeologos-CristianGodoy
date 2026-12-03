# Colegio de Geólogos de Catamarca

Aplicación web institucional y de gestión para el **Colegio de Geólogos de Catamarca**. Centraliza la información institucional, ofrece un directorio público de profesionales matriculados y proporciona herramientas de administración de perfiles, contenidos y documentos con permisos diferenciados por rol.

**Sitio desplegado:** https://colegiogeologoscatamarca.onrender.com/

> Proyecto desarrollado para el **Colegio de Geólogos de Catamarca** en el marco de la materia **Trabajo de Inserción Laboral**, correspondiente a la carrera **Tecnicatura Universitaria en Diseño de Software** de la **Universidad Nacional de Catamarca (UNCA)**.

## Características principales

- **Sitio institucional público:** información del Colegio (*Quiénes somos*), servicios profesionales, beneficios, convenios, convocatorias laborales, noticias, novedades, eventos y documentación pública.
- **Directorio público de matriculados:** búsqueda por nombre, apellido o número de matrícula, filtrado por especialidad y visualización diferenciada del estado de matrícula.
- **Autenticación y roles:** sistema de cuentas basado en Django con permisos diferenciados para **Matriculado**, **Colaborador** y **Administrador**, incluyendo cambio obligatorio de contraseña en primer ingreso.
- **Panel privado del matriculado:** consulta de datos profesionales y edición de datos de contacto (correo electrónico, teléfono) junto con preferencias independientes de visibilidad pública.
- **Gestión de contenidos y documentos:** creación y publicación de noticias, novedades, eventos y documentación institucional (almacenada en Supabase Storage).
- **Administración:** gestión de matriculados, estados de matrícula, especialidades, usuarios y permisos.

## Stack tecnológico

- **Backend:** Python, [Django 5.2](https://www.djangoproject.com/)
- **Frontend:** HTML, JavaScript, [Tailwind CSS 3](https://tailwindcss.com/)
- **Base de datos:** PostgreSQL (administrado en [Supabase](https://supabase.com/), conectado vía `dj-database-url`)
- **Almacenamiento de archivos:** Supabase Storage
- **Estáticos y servidor WSGI:** WhiteNoise + Gunicorn
- **Despliegue:** Render

## Estructura del proyecto

```text
colegio_geologos/
├── apps/
│   ├── accounts/       # Usuarios, autenticación, middleware y roles
│   ├── content/        # Noticias, novedades y eventos institucionales
│   ├── directory/      # Directorio de matriculados y especialidades
│   └── documents/      # Gestión y validación de documentos institucionales
├── core/               # Configuración de Django, URLs, vistas base, storage y test_settings
├── docs/               # Documentación funcional, técnica y de seguimiento del proyecto
├── static/             # Archivos estáticos fuente (CSS de Tailwind, JS, imágenes)
├── templates/          # Plantillas HTML de Django
├── .env.example        # Plantilla de variables de entorno
├── build.sh            # Script de build para despliegue en Render
├── manage.py
├── package.json        # Scripts de compilación de Tailwind CSS
├── requirements.txt    # Dependencias de Python
└── tailwind.config.js
```

## Requisitos previos

- **Python** 3.11 o superior
- **Node.js** y **npm** (para compilar Tailwind CSS)
- **PostgreSQL** local o un proyecto configurado en **Supabase** (base de datos y Storage)

## Instalación y ejecución local

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/til-unca-2026/ColegioGeologos-CristianGodoy.git
   cd ColegioGeologos-CristianGodoy
   ```

2. **Crear y activar un entorno virtual:**

   En Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   En Linux / macOS:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Instalar dependencias de Python:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Instalar dependencias de Node y compilar Tailwind CSS:**

   ```bash
   npm install
   npm run build:css
   ```

5. **Configurar variables de entorno:**

   Copiar `.env.example` a `.env` y completar los valores correspondientes:

   ```bash
   cp .env.example .env
   ```

   | Variable | Descripción |
   | --- | --- |
   | `SECRET_KEY` | Clave secreta de Django (obligatoria). |
   | `DEBUG` | `True` en desarrollo local, `False` en producción. |
   | `ALLOWED_HOSTS` | Hosts permitidos separados por coma (ej. `localhost,127.0.0.1`). |
   | `CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS confiables para CSRF en producción (opcional en local). |
   | `DATABASE_URL` | Cadena de conexión PostgreSQL (o `sqlite:///db.sqlite3` para desarrollo local rápido). |
   | `SUPABASE_URL` | URL del proyecto en Supabase para Storage. |
   | `SUPABASE_KEY` | Clave de API de Supabase. |
   | `SUPABASE_STORAGE_BUCKET` | Nombre del bucket de almacenamiento (por defecto `colegio-media`). |
   | `EMAIL_BACKEND` / `EMAIL_*` | Configuración SMTP (si no se define, usa la consola en desarrollo). |

6. **Aplicar migraciones y crear un superusuario:**

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. **Iniciar el servidor de desarrollo:**

   ```bash
   python manage.py runserver
   ```

   Si vas a modificar estilos de Tailwind en tiempo real, ejecutá en otra terminal:

   ```bash
   npm run watch:css
   ```

   La aplicación quedará disponible en `http://127.0.0.1:8000/`.

## Pruebas

El proyecto incluye una configuración aislada (`core/test_settings.py`) que ejecuta la suite de pruebas sobre SQLite en memoria y con hasher rápido:

```bash
python manage.py test --settings=core.test_settings
```

## Despliegue

El proyecto está preparado para desplegarse en **Render** utilizando el script [`build.sh`](build.sh), que ejecuta automáticamente:

1. Instalación de dependencias Python (`pip install -r requirements.txt`)
2. Instalación de dependencias Node y compilación minificada de Tailwind (`npm ci && npm run build:css`)
3. Recolección de archivos estáticos para WhiteNoise (`python manage.py collectstatic --no-input`)
4. Aplicación de migraciones (`python manage.py migrate`)

- **Build Command:** `./build.sh`
- **Start Command:** `gunicorn core.wsgi:application`

En producción asegurate de definir `DEBUG=False`, una `SECRET_KEY` segura, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DATABASE_URL` y las credenciales de Supabase y SMTP en las variables de entorno del servicio.

## Documentación del proyecto

La documentación completa de análisis, diseño y planificación se encuentra en la carpeta `docs/`:

- [00 - Necesidades iniciales](docs/00%20-%20Necesidades%20iniciales.md)
- [01 - Metodología](docs/01%20-%20Metodologia.md)
- [02 - Objetivos](docs/02%20-%20Objetivos.md)
- [03 - Alcance](docs/03%20-%20Alcance.md)
- [04 - Fuera de alcance](docs/04%20-%20Fuera%20de%20alcance.md)
- [05 - Cronograma](docs/05%20-%20Cronograma.md)
- [06 - Actores](docs/06%20-%20Actores.md)
- [07 - Casos de uso](docs/07%20-%20Casos%20de%20uso.md)
- [08 - Requisitos funcionales](docs/08%20-%20Requisitos%20funcionales.md)
- [09 - Requisitos no funcionales](docs/09%20-%20Requisitos%20no%20funcionales.md)
- [10 - Arquitectura](docs/10%20-%20Arquitectura.md)
- [11 - Modelo de datos](docs/11%20-%20Modelo%20de%20datos.md)
- [12 - Mockups](docs/12%20-%20Mockups.md)
- [13 - Entregables](docs/13%20-%20Entregables.md)
- [14 - Manual de usuario](docs/14%20-%20Manual%20de%20usuario.md)

## Autor

- **Cristian Godoy** — [@CristianGodoy81](https://github.com/CristianGodoy81)

## Licencia

Todos los derechos reservados. Proyecto desarrollado con fines académicos (UNCA) y para uso institucional del **Colegio de Geólogos de Catamarca**. No se autoriza su redistribución ni uso comercial sin consentimiento previo.
