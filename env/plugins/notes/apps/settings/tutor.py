from .common import *

SECRET_KEY = "6kQl9rFre8MlzPhdYAJaI1Zf"
ALLOWED_HOSTS = [
    "notes",
    "notes.staging.teak.talentsprint.com",
    "notes.staging.teak.talentsprint.com:8120",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "HOST": "mysql",
        "PORT": 3306,
        "NAME": "notes",
        "USER": "notes",
        "PASSWORD": "aumHhzW5",
        "OPTIONS": {
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

CLIENT_ID = "notes"
CLIENT_SECRET = "8Vb1k81jIknKKlVioVIj1N13"

# Meilisearch credentials
ES_DISABLED = True
MEILISEARCH_ENABLED = True
MEILISEARCH_URL = "http://meilisearch:7700"
MEILISEARCH_API_KEY = "5cc6c31359ef7d1a3edef5793f255b53b00f8db16a44621dc95b7eeca1c66c1c"
MEILISEARCH_INDEX = "tutor_student_notes"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
        },
    },
    "loggers": {
        "": {
            "handlers": ["console"],
            "level": "INFO",
        },
    },
}

