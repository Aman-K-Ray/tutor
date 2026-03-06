# -*- coding: utf-8 -*-
import os
from cms.envs.devstack import *

LMS_BASE = "staging.teak.talentsprint.com:8000"
LMS_ROOT_URL = "http://" + LMS_BASE

CMS_BASE = "studio.staging.teak.talentsprint.com:8001"
CMS_ROOT_URL = "http://" + CMS_BASE

# Authentication
SOCIAL_AUTH_EDX_OAUTH2_KEY = "cms-sso-dev"
SOCIAL_AUTH_EDX_OAUTH2_PUBLIC_URL_ROOT = LMS_ROOT_URL

FEATURES["PREVIEW_LMS_BASE"] = "preview.staging.teak.talentsprint.com:8000"

####### Settings common to LMS and CMS
import json
import os

from xmodule.modulestore.modulestore_settings import update_module_store_settings

# Mongodb connection parameters: simply modify `mongodb_parameters` to affect all connections to MongoDb.
mongodb_parameters = {
    "db": "openedx",
    "host": "mongodb",
    "port": 27017,
    "user": None,
    "password": None,
    # Connection/Authentication
    "connect": False,
    "ssl": False,
    "authsource": "admin",
    "replicaSet": None,
    
}
DOC_STORE_CONFIG = mongodb_parameters
CONTENTSTORE = {
    "ENGINE": "xmodule.contentstore.mongo.MongoContentStore",
    "ADDITIONAL_OPTIONS": {},
    "DOC_STORE_CONFIG": DOC_STORE_CONFIG
}
# Load module store settings from config files
update_module_store_settings(MODULESTORE, doc_store_settings=DOC_STORE_CONFIG)
DATA_DIR = "/openedx/data/modulestore"

for store in MODULESTORE["default"]["OPTIONS"]["stores"]:
   store["OPTIONS"]["fs_root"] = DATA_DIR

# Behave like memcache when it comes to connection errors
DJANGO_REDIS_IGNORE_EXCEPTIONS = True

# Meilisearch connection parameters
MEILISEARCH_ENABLED = True
MEILISEARCH_URL = "http://meilisearch:7700"
MEILISEARCH_PUBLIC_URL = "https://meilisearch.staging.teak.talentsprint.com"
MEILISEARCH_INDEX_PREFIX = "tutor_"
MEILISEARCH_API_KEY = "5cc6c31359ef7d1a3edef5793f255b53b00f8db16a44621dc95b7eeca1c66c1c"
MEILISEARCH_MASTER_KEY = "e7GwqzquOdZ3jXEJ2NjZ3ooN"
SEARCH_ENGINE = "search.meilisearch.MeilisearchEngine"

# Common cache config
CACHES = {
    "default": {
        "KEY_PREFIX": "default",
        "VERSION": "1",
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "general": {
        "KEY_PREFIX": "general",
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "mongo_metadata_inheritance": {
        "KEY_PREFIX": "mongo_metadata_inheritance",
        "TIMEOUT": 300,
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "configuration": {
        "KEY_PREFIX": "configuration",
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "celery": {
        "KEY_PREFIX": "celery",
        "TIMEOUT": 7200,
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "course_structure_cache": {
        "KEY_PREFIX": "course_structure",
        "TIMEOUT": 604800, # 1 week
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    },
    "ora2-storage": {
        "KEY_PREFIX": "ora2-storage",
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://@redis:6379/1",
    }
}

# The default Django contrib site is the one associated to the LMS domain name. 1 is
# usually "example.com", so it's the next available integer.
SITE_ID = 2

# Contact addresses
CONTACT_MAILING_ADDRESS = "Teak - Edx - https://staging.teak.talentsprint.com"
DEFAULT_FROM_EMAIL = ENV_TOKENS.get("DEFAULT_FROM_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
DEFAULT_FEEDBACK_EMAIL = ENV_TOKENS.get("DEFAULT_FEEDBACK_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
SERVER_EMAIL = ENV_TOKENS.get("SERVER_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
TECH_SUPPORT_EMAIL = ENV_TOKENS.get("TECH_SUPPORT_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
CONTACT_EMAIL = ENV_TOKENS.get("CONTACT_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
BUGS_EMAIL = ENV_TOKENS.get("BUGS_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
UNIVERSITY_EMAIL = ENV_TOKENS.get("UNIVERSITY_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
PRESS_EMAIL = ENV_TOKENS.get("PRESS_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
PAYMENT_SUPPORT_EMAIL = ENV_TOKENS.get("PAYMENT_SUPPORT_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
BULK_EMAIL_DEFAULT_FROM_EMAIL = ENV_TOKENS.get("BULK_EMAIL_DEFAULT_FROM_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
API_ACCESS_MANAGER_EMAIL = ENV_TOKENS.get("API_ACCESS_MANAGER_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])
API_ACCESS_FROM_EMAIL = ENV_TOKENS.get("API_ACCESS_FROM_EMAIL", ENV_TOKENS["CONTACT_EMAIL"])

# Get rid completely of coursewarehistoryextended, as we do not use the CSMH database
INSTALLED_APPS.remove("lms.djangoapps.coursewarehistoryextended")
DATABASE_ROUTERS.remove(
    "openedx.core.lib.django_courseware_routers.StudentModuleHistoryExtendedRouter"
)

# Set uploaded media file path
MEDIA_ROOT = "/openedx/media/"

# Video settings
VIDEO_IMAGE_SETTINGS["STORAGE_KWARGS"]["location"] = MEDIA_ROOT
VIDEO_TRANSCRIPTS_SETTINGS["STORAGE_KWARGS"]["location"] = MEDIA_ROOT

GRADES_DOWNLOAD = {
    "STORAGE_TYPE": "",
    "STORAGE_KWARGS": {
        "base_url": "/media/grades/",
        "location": "/openedx/media/grades",
    },
}

# ORA2
ORA2_FILEUPLOAD_BACKEND = "filesystem"
ORA2_FILEUPLOAD_ROOT = "/openedx/data/ora2"
FILE_UPLOAD_STORAGE_BUCKET_NAME = "openedxuploads"
ORA2_FILEUPLOAD_CACHE_NAME = "ora2-storage"

# Change syslog-based loggers which don't work inside docker containers
LOGGING["handlers"]["local"] = {
    "class": "logging.handlers.WatchedFileHandler",
    "filename": os.path.join(LOG_DIR, "all.log"),
    "formatter": "standard",
}
LOGGING["handlers"]["tracking"] = {
    "level": "DEBUG",
    "class": "logging.handlers.WatchedFileHandler",
    "filename": os.path.join(LOG_DIR, "tracking.log"),
    "formatter": "standard",
}
LOGGING["loggers"]["tracking"]["handlers"] = ["console", "local", "tracking"]

# Silence some loggers (note: we must attempt to get rid of these when upgrading from one release to the next)
LOGGING["loggers"]["blockstore.apps.bundles.storage"] = {"handlers": ["console"], "level": "WARNING"}

# These warnings are visible in simple commands and init tasks
import warnings

from django.utils.deprecation import RemovedInDjango50Warning, RemovedInDjango51Warning
warnings.filterwarnings("ignore", category=RemovedInDjango50Warning)
warnings.filterwarnings("ignore", category=RemovedInDjango51Warning)

warnings.filterwarnings("ignore", category=DeprecationWarning, module="wiki.plugins.links.wiki_plugin")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="boto.plugin")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="botocore.vendored.requests.packages.urllib3._collections")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="pkg_resources")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="fs")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="fs.opener")
SILENCED_SYSTEM_CHECKS = ["2_0.W001", "fields.W903"]

# Email
EMAIL_USE_SSL = False
# Forward all emails from edX's Automated Communication Engine (ACE) to django.
ACE_ENABLED_CHANNELS = ["django_email"]
ACE_CHANNEL_DEFAULT_EMAIL = "django_email"
ACE_CHANNEL_TRANSACTIONAL_EMAIL = "django_email"
EMAIL_FILE_PATH = "/tmp/openedx/emails"

# Language/locales
LOCALE_PATHS.append("/openedx/locale/contrib/locale")
LOCALE_PATHS.append("/openedx/locale/user/locale")
LANGUAGE_COOKIE_NAME = "openedx-language-preference"

# Allow the platform to include itself in an iframe
X_FRAME_OPTIONS = "SAMEORIGIN"


JWT_AUTH["JWT_ISSUER"] = "https://staging.teak.talentsprint.com/oauth2"
JWT_AUTH["JWT_AUDIENCE"] = "openedx"
JWT_AUTH["JWT_SECRET_KEY"] = "3TFPMp2u2zSNMz91w4Lktm0Q"
JWT_AUTH["JWT_PRIVATE_SIGNING_JWK"] = json.dumps(
    {
        "kid": "openedx",
        "kty": "RSA",
        "e": "AQAB",
        "d": "Tk48eycU5BhE7tF4lwdLnm3nd17nwRweXXeHJb8brctUvH7aq8XnvVCF09tWBZxedZ3pU5WbSyL2eeSIURVXvjoHky9zyjBUAxRi74KHtLm7VLwUwuW3Z0hpDwM7WECyP2cZ1Y0J4KgA0uShI__yF3fSzZWMRaK-etai8HwPVkOLgHvqpz4T5Zsx3VtNgxtDY13SFZBTutsTZQlt6aGCDG_WSKWYXAjf-YDwBy_pAOPNXwp91r2ED65zrMOYk5NvAekFfKfhNWhbQC2rF03a7NkKJ0rWt97qx9FDaIkDFryzvU1lcyJ6wg9whtUhPhfpcRBUROP3r9Lcc6m-9v40BQ",
        "n": "nNuVECuRck3dFELhdtUeNXxbVvFibT9GKSAsDBlU8aZNUnYJXPwzgva0lLWUGueAYR9wacgDctxG_f84G5ZPitTcakBjmvf7NOfgazWlzpMuwY_yWIQ5SNKknG7o58RtQ7uvQSGySGyePNclylDIXqmMGKKEdyWBLKIEG-EbVYtpQErkZZttce8UYh0EngkFseZxzSrCJKznO_Z-vlQbsMgEo3-TAaMdPpqQwrPJoWIdhREbU6x65HqCfaNC2B8gYlUFQcydVZpm-amPjMFtKG6ZCYk4_EJNkeKpspomX4NOIIAZGLaFdppDhl7sGfmzIKdiILBcVom56z65Zvq7SQ",
        "p": "xmmPfZCvO9HJ0uZ57RV3GGA7gLcV28zave8nrHTD5dqvIAFZIwUkBOx37n5N7abBL90aB3OVvVm3Uo27aKlUBIklxIwoLuBe2lJCQgnuiz2_mmE03MZmxVbmiLe5980abBVxBHv-akJMjCrJrfWbpkmoPBNQkw7vXC8NpJa91I8",
        "q": "ymJuOc6qPRFWLAf8rX1_9yxVpjN5yfQk1b1J_XalVOSU5JkrGdTo2nC4_x0kV349wZ67rHJqVT7P5kohQl_2rgq-8SqYS-Ti6AS8pvqGrxkHh-5cR1gf6iyKSStKobzMMKhffSVOq2iuMJ9a7sJKqguumUrZzr4yhc8cOT9Gzqc",
        "dq": "DE5Z53fykA4K0FiX-7Ci5FO0zYtZv3bx-nEtG5VoTjYr-454uXRhyE6MYS7Tc-KAPNK7FKxMXOyZ1aXyScfuBv0uSRnO8uZzCaqoEfsvz1vVQmWzBL-OCT42FmbkfdsuC1NhowlutCuEU_6Ml_IGejqFnlqXzeNwzQQf8jcvxgc",
        "dp": "twCgD4GGjtcVnsdjh-_3c-02lKbJq3zL-Ml_v0nHcdb9FbkInQtdyIjOqZOnjt3ya5I0MtFCOG5qbuM5CvS7AJ_6zMk1Ot9JvXaHlF-SvK0Mb3jfCA6atcNMSKelCFEN4Mj5_9fZtepGrjW85Q2XLY3cdOSfubPZxB3GKJu8pTM",
        "qi": "JZaUKr4St0dGSNXkN6boS0tQK1Mr6AuaviLRUtS_uRfNFSSNbGkePppJsmQEqqUJL80JIE7UOwz6Jwb4qDS_q0jvtRow6hh8Tqd4fPcbhth2ULltIkOucu9mojW-X1HbF7tW8T0tiPBIUQNra1YxvOwUEqNdptdCfL4dPU1KsUU",
    }
)
JWT_AUTH["JWT_PUBLIC_SIGNING_JWK_SET"] = json.dumps(
    {
        "keys": [
            {
                "kid": "openedx",
                "kty": "RSA",
                "e": "AQAB",
                "n": "nNuVECuRck3dFELhdtUeNXxbVvFibT9GKSAsDBlU8aZNUnYJXPwzgva0lLWUGueAYR9wacgDctxG_f84G5ZPitTcakBjmvf7NOfgazWlzpMuwY_yWIQ5SNKknG7o58RtQ7uvQSGySGyePNclylDIXqmMGKKEdyWBLKIEG-EbVYtpQErkZZttce8UYh0EngkFseZxzSrCJKznO_Z-vlQbsMgEo3-TAaMdPpqQwrPJoWIdhREbU6x65HqCfaNC2B8gYlUFQcydVZpm-amPjMFtKG6ZCYk4_EJNkeKpspomX4NOIIAZGLaFdppDhl7sGfmzIKdiILBcVom56z65Zvq7SQ",
            }
        ]
    }
)
JWT_AUTH["JWT_ISSUERS"] = [
    {
        "ISSUER": "https://staging.teak.talentsprint.com/oauth2",
        "AUDIENCE": "openedx",
        "SECRET_KEY": "3TFPMp2u2zSNMz91w4Lktm0Q"
    }
]

# Enable/Disable some features globally
FEATURES["ENABLE_DISCUSSION_SERVICE"] = False
FEATURES["PREVENT_CONCURRENT_LOGINS"] = False
FEATURES["ENABLE_CORS_HEADERS"] = True

# CORS
CORS_ALLOW_CREDENTIALS = True
CORS_ORIGIN_ALLOW_ALL = False
CORS_ALLOW_INSECURE = False
CORS_ALLOW_HEADERS = corsheaders_default_headers + ('use-jwt-cookie',)

# Add your MFE and third-party app domains here
CORS_ORIGIN_WHITELIST = []

# Disable codejail support
# explicitely configuring python is necessary to prevent unsafe calls
import codejail.jail_code
codejail.jail_code.configure("python", "nonexistingpythonbinary", user=None)
# another configuration entry is required to override prod/dev settings
CODE_JAIL = {
    "python_bin": "nonexistingpythonbinary",
    "user": None,
}

OPENEDX_LEARNING = {
    'MEDIA': {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
        "OPTIONS": {
            "location": "/openedx/media-private/openedx-learning",
        }
    }
}

# Forum configuration
FORUM_SEARCH_BACKEND = "forum.search.meilisearch.MeilisearchBackend"
FEATURES["ENABLE_DISCUSSION_SERVICE"] = True
# Forum mongodb configuration, for existing platforms still running mongodb
FORUM_MONGODB_DATABASE = "cs_comments_service"
FORUM_MONGODB_CLIENT_PARAMETERS = {
    "host": "mongodb",
    "port": 27017,
    
    
    "ssl": False,
}
{}


FORUM_MONGODB_CLIENT_PARAMETERS["authSource"] = "admin"


# Student notes
FEATURES["ENABLE_EDXNOTES"] = True
######## End of settings common to LMS and CMS

######## Common CMS settings
STUDIO_NAME = "Teak - Edx - Studio"

CACHES["staticfiles"] = {
    "KEY_PREFIX": "staticfiles_cms",
    "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    "LOCATION": "staticfiles_cms",
}

# Authentication
SOCIAL_AUTH_EDX_OAUTH2_SECRET = "10oHOutw7441uKBN8akXaCiJ"
SOCIAL_AUTH_EDX_OAUTH2_URL_ROOT = "http://lms:8000"
SOCIAL_AUTH_REDIRECT_IS_HTTPS = False  # scheme is correctly included in redirect_uri
SESSION_COOKIE_NAME = "sessionid"

MAX_ASSET_UPLOAD_FILE_SIZE_IN_MB = 100

FRONTEND_LOGIN_URL = LMS_ROOT_URL + '/login'
FRONTEND_REGISTER_URL = LMS_ROOT_URL + '/register'

# Create folders if necessary
for folder in [LOG_DIR, MEDIA_ROOT, STATIC_ROOT_BASE, ORA2_FILEUPLOAD_ROOT]:
    if not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)



######## End of common CMS settings

LMS_BASE = "staging.teak.talentsprint.com:8000"
LMS_ROOT_URL = "http://" + LMS_BASE

CMS_BASE = "studio.staging.teak.talentsprint.com:8001"
CMS_ROOT_URL = "http://" + CMS_BASE

MEILISEARCH_PUBLIC_URL = "https://meilisearch.staging.teak.talentsprint.com:7700"

# Authentication
SOCIAL_AUTH_EDX_OAUTH2_KEY = "cms-sso-dev"
SOCIAL_AUTH_EDX_OAUTH2_PUBLIC_URL_ROOT = LMS_ROOT_URL

FEATURES["PREVIEW_LMS_BASE"] = "preview.staging.teak.talentsprint.com:8000"

# Setup correct webpack configuration file for development
WEBPACK_CONFIG_PATH = "webpack.dev.config.js"


# MFE-specific settings

COURSE_AUTHORING_MICROFRONTEND_URL = "http://staging.teak.talentsprint.com:2001/course-authoring"
CORS_ORIGIN_WHITELIST.append("http://staging.teak.talentsprint.com:2001")
LOGIN_REDIRECT_WHITELIST.append("staging.teak.talentsprint.com:2001")
CSRF_TRUSTED_ORIGINS.append("http://staging.teak.talentsprint.com:2001")
