"""
Configuración de Django para el proyecto gestor_tareas
"""

from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-tu-clave-secreta-aqui'  # En producción, usa variables de entorno

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG = True para desarrollo, False para producción
DEBUG = True  # Cambia a False en producción

# Hosts permitidos para acceder a la aplicación
# En desarrollo: ['127.0.0.1', 'localhost']
# En producción: ['tudominio.com', 'www.tudominio.com']
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',       # Panel de administración
    'django.contrib.auth',        # Sistema de autenticación
    'django.contrib.contenttypes', # Framework de tipos de contenido
    'django.contrib.sessions',    # Framework de sesiones
    'django.contrib.messages',    # Framework de mensajes
    'django.contrib.staticfiles', # Gestión de archivos estáticos
    'tareas',                     # Nuestra aplicación
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'gestor_tareas.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # Directorios adicionales de templates
        'APP_DIRS': True,  # Busca templates en cada app
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'gestor_tareas.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

# Idioma de la aplicación
LANGUAGE_CODE = 'es-es'  # Español

# Zona horaria
TIME_ZONE = 'America/Santiago'  # Zona horaria de Chile

USE_I18N = True  # Internacionalización activada

USE_TZ = True  # Uso de zonas horarias


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'  # URL para archivos estáticos

# Directorio donde se recopilarán los archivos estáticos en producción
STATIC_ROOT = BASE_DIR / 'staticfiles'


# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ============= CONFIGURACIÓN DE AUTENTICACIÓN =============

# URL a la que se redirige después de iniciar sesión
LOGIN_REDIRECT_URL = 'tareas:lista_tareas'

# URL a la que se redirige después de cerrar sesión
LOGOUT_REDIRECT_URL = 'tareas:login'

# URL de la página de login
LOGIN_URL = 'tareas:login'


# ============= CONFIGURACIÓN DE MENSAJES =============

from django.contrib.messages import constants as messages

# Personaliza las clases CSS de los mensajes para Bootstrap
MESSAGE_TAGS = {
    messages.DEBUG: 'alert-secondary',
    messages.INFO: 'alert-info',
    messages.SUCCESS: 'alert-success',
    messages.WARNING: 'alert-warning',
    messages.ERROR: 'alert-danger',
}


# ============= CONFIGURACIÓN DE SEGURIDAD (PRODUCCIÓN) =============

# Estas configuraciones deben activarse en producción
if not DEBUG:
    # Forzar HTTPS
    SECURE_SSL_REDIRECT = True
    
    # Cookie de sesión segura
    SESSION_COOKIE_SECURE = True
    
    # Cookie CSRF segura
    CSRF_COOKIE_SECURE = True
    
    # Prevenir que el navegador adivine el tipo de contenido
    SECURE_CONTENT_TYPE_NOSNIFF = True
    
    # Protección XSS del navegador
    SECURE_BROWSER_XSS_FILTER = True
    
    # Política de seguridad estricta de transporte HTTP
    SECURE_HSTS_SECONDS = 31536000  # 1 año
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    
    # Protección contra clickjacking
    X_FRAME_OPTIONS = 'DENY'