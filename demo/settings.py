import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
SECRET_KEY = "demo-only"
DEBUG = True
ALLOWED_HOSTS = ["*"]
ROOT_URLCONF = "urls"
INSTALLED_APPS = [
    "admin_huaguo",  # before django.contrib.admin
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "library",
]
MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]
if os.environ.get("HUAGUO_OFF"):  # stock admin, for before/after comparison
    INSTALLED_APPS.remove("admin_huaguo")
if os.environ.get("HUAGUO_AUTOLOGIN"):  # demo screenshots only
    MIDDLEWARE.append("autologin.middleware")
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]
DATABASES = {
    "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}
}
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True

# Example customisation:
if os.environ.get("HUAGUO_THEME_DEMO"):  # README screenshot of a customised palette
    ADMIN_HUAGUO = {
        "radius": "4px",
        "light": {
            "primary": "#faa2c1",
            "secondary": "#a61e4d",
            "link-fg": "#a61e4d",
            "button-fg": "#a61e4d",
            "button-bg": "#ffdeeb",
            "default-button-bg": "#a61e4d",
            "tint": "#fff0f6",
            "selected-bg": "#ffdeeb",
            "link-selected-fg": "#a61e4d",
        },
    }
