from .base import *

SECRET_KEY = 'django-insecure-#()(top9i)w#qvu$hy*+8fa+mdxam7)*mt3d)mce782m12&u&h'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Database for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}