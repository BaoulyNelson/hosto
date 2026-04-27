# ============================================================
# Configuration principale - Baouly's Hospital
# Django 4.2.16 | MySQL | PyMySQL
# ============================================================
from pathlib import Path
from decouple import config

# Répertoire racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# ---- Sécurité ----
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost').split(',')

# ---- Applications installées ----
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Applications de l'hôpital
    'patients',
    'medecins',
    'dossiers',
    'consultations',
    'prescriptions',
    'core',
    'registration',
]

# ---- Middleware ----
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ---- URLs ----
ROOT_URLCONF = 'hopital_baouly.urls'

# ---- Templates ----
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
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

# ---- WSGI ----
WSGI_APPLICATION = 'hopital_baouly.wsgi.application'

# ---- Base de données MySQL (XAMPP) ----
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': config('DB_NAME', default='hopital_baouly'),
        'USER': config('DB_USER', default='root'),
        'PASSWORD': config('DB_PASSWORD', default=''),
        'HOST': config('DB_HOST', default='127.0.0.1'),
        'PORT': config('DB_PORT', default='3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

# ---- Validation des mots de passe ----
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ---- Internationalisation ----
LANGUAGE_CODE = config('LANGUAGE_CODE', default='fr-fr')
TIME_ZONE = config('TIME_ZONE', default='America/Port-au-Prince')
USE_I18N = True
USE_L10N = True
USE_TZ = True

# ---- Fichiers statiques ----
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# ---- Fichiers médias ----
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ---- Clé primaire par défaut ----
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================
# Configuration des Sessions (Authentification)
# ============================================================
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_NAME = 'hopital_baouly_session'
SESSION_COOKIE_AGE = 3600 * 8          # Durée : 8 heures
SESSION_COOKIE_HTTPONLY = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = False
SESSION_SAVE_EVERY_REQUEST = True

# ============================================================
# Pagination globale
# ============================================================
NOMBRE_ELEMENTS_PAR_PAGE = 10

# ============================================================
# Redirection après connexion / déconnexion
# ============================================================

LOGIN_URL           = '/registration/connexion/'
LOGIN_REDIRECT_URL  = '/registration/redirection/'  # ← RedirectionApresConnexion
LOGOUT_REDIRECT_URL = '/registration/connexion/'
# ============================================================
# Messages Flash
# ============================================================
from django.contrib.messages import constants as messages_constants
MESSAGE_TAGS = {
    messages_constants.DEBUG:   'secondary',
    messages_constants.INFO:    'info',
    messages_constants.SUCCESS: 'success',
    messages_constants.WARNING: 'warning',
    messages_constants.ERROR:   'danger',
}
