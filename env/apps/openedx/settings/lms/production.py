# -*- coding: utf-8 -*-
import os
from lms.envs.production import *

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


# Determines which origins are trusted for unsafe requests eg. POST requests.
CSRF_TRUSTED_ORIGINS = ENV_TOKENS.get('CSRF_TRUSTED_ORIGINS', [])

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

# REMOVE-AFTER-V20: check if we can remove these lines after upgrade.
from django.utils.deprecation import RemovedInDjango50Warning, RemovedInDjango51Warning
# RemovedInDjango5xWarning: 'xxx' is deprecated. Use 'yyy' in 'zzz' instead.
warnings.filterwarnings("ignore", category=RemovedInDjango50Warning)
warnings.filterwarnings("ignore", category=RemovedInDjango51Warning)
# DeprecationWarning: 'imghdr' is deprecated and slated for removal in Python 3.13
warnings.filterwarnings("ignore", category=DeprecationWarning, module="pgpy.constants")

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
FEATURES["PREVENT_CONCURRENT_LOGINS"] = True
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

######## Common LMS settings
LOGIN_REDIRECT_WHITELIST = []

# Better layout of honor code/tos links during registration
REGISTRATION_EXTRA_FIELDS["terms_of_service"] = "hidden"
REGISTRATION_EXTRA_FIELDS["honor_code"] = "hidden"

# Fix media files paths
PROFILE_IMAGE_BACKEND["options"]["location"] = os.path.join(
    MEDIA_ROOT, "profile-images/"
)

COURSE_CATALOG_VISIBILITY_PERMISSION = "see_in_catalog"
COURSE_ABOUT_VISIBILITY_PERMISSION = "see_about_page"

# Allow insecure oauth2 for local interaction with local containers
OAUTH_ENFORCE_SECURE = False

# Email settings
DEFAULT_EMAIL_LOGO_URL = "https://static.talentsprint.com/iitk-logo.png"
BULK_EMAIL_SEND_USING_EDX_ACE = False
FEATURES["ENABLE_FOOTER_MOBILE_APP_LINKS"] = False

# Branding
MOBILE_STORE_ACE_URLS = {}
SOCIAL_MEDIA_FOOTER_ACE_URLS = {}

# Make it possible to hide courses by default from the studio
SEARCH_SKIP_SHOW_IN_CATALOG_FILTERING = False

# Caching
CACHES["staticfiles"] = {
    "KEY_PREFIX": "staticfiles_lms",
    "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    "LOCATION": "staticfiles_lms",
}

# Enable search features
FEATURES["ENABLE_COURSE_DISCOVERY"] = True
FEATURES["ENABLE_COURSEWARE_SEARCH"] = True
FEATURES["ENABLE_DASHBOARD_SEARCH"] = True

# Create folders if necessary
for folder in [DATA_DIR, LOG_DIR, MEDIA_ROOT, STATIC_ROOT_BASE, ORA2_FILEUPLOAD_ROOT]:
    if not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)

# MFE: enable API and set a low cache timeout for the settings. otherwise, weird
# configuration bugs occur. Also, the view is not costly at all, and it's also cached on
# the frontend. (5 minutes, hardcoded)
ENABLE_MFE_CONFIG_API = True
MFE_CONFIG_API_CACHE_TIMEOUT = 1

# MFE-specific settings

FEATURES['ENABLE_AUTHN_MICROFRONTEND'] = True


FEATURES['ENABLE_NEW_BULK_EMAIL_EXPERIENCE'] = False


LEARNER_HOME_MFE_REDIRECT_PERCENTAGE = 100

# Student notes
EDXNOTES_CLIENT_NAME = "notes"

######## End of common LMS settings

ALLOWED_HOSTS = [
    ENV_TOKENS.get("LMS_BASE"),
    FEATURES["PREVIEW_LMS_BASE"],
    "lms",
]
CORS_ORIGIN_WHITELIST.append("https://staging.teak.talentsprint.com")


# Properly set the "secure" attribute on session/csrf cookies. This is required in
# Chrome to support samesite=none cookies.
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = "None"
SOCIAL_AUTH_REDIRECT_IS_HTTPS = True
SESSION_COOKIE_NAME = "sessionid"
CSRF_COOKIE_SAMESITE = "None"
#CSRF_COOKIE_HTTPONLY = True

# CMS authentication
IDA_LOGOUT_URI_LIST.append("https://studio.staging.teak.talentsprint.com/logout/")

# Required to display all courses on start page
SEARCH_SKIP_ENROLLMENT_START_DATE_FILTERING = True

# Dynamic config API settings
# https://openedx.github.io/frontend-platform/module-Config.html
MFE_CONFIG = {
    "BASE_URL": "staging.teak.talentsprint.com",
    "CSRF_TOKEN_API_PATH": "/csrf/api/v1/token",
    "CREDENTIALS_BASE_URL": "",
    "DISCOVERY_API_BASE_URL": "",
    "FAVICON_URL": "https://staging.teak.talentsprint.com/favicon.ico",
    "INFO_EMAIL": "support@talentsprint.com",
    "LANGUAGE_PREFERENCE_COOKIE_NAME": "openedx-language-preference",
    "LMS_BASE_URL": "https://staging.teak.talentsprint.com",
    "LOGIN_URL": "https://staging.teak.talentsprint.com/login",
    "LOGO_URL": "https://staging.teak.talentsprint.com/theming/asset/images/logo.png",
    "LOGO_WHITE_URL": "https://staging.teak.talentsprint.com/theming/asset/images/logo.png",
    "LOGO_TRADEMARK_URL": "https://staging.teak.talentsprint.com/theming/asset/images/logo.png",
    "LOGOUT_URL": "https://staging.teak.talentsprint.com/logout",
    "MARKETING_SITE_BASE_URL": "https://staging.teak.talentsprint.com",
    "PASSWORD_RESET_SUPPORT_LINK": "mailto:support@talentsprint.com",
    "REFRESH_ACCESS_TOKEN_ENDPOINT": "https://staging.teak.talentsprint.com/login_refresh",
    "SITE_NAME": "Teak - Edx",
    "STUDIO_BASE_URL": "https://studio.staging.teak.talentsprint.com",
    "USER_INFO_COOKIE_NAME": "user-info",
    "ACCESS_TOKEN_COOKIE_NAME": "edx-jwt-cookie-header-payload",
    "ALLOW_PUBLIC_ACCOUNT_CREATION" : False,
    "ENABLE_ACCOUNT_DELETION" : False,
    "SHOW_REGISTRATION_LINKS": False
}

# MFE-specific settings


AUTHN_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/authn"
AUTHN_MICROFRONTEND_DOMAIN  = "staging.teak.talentsprint.com/authn"
MFE_CONFIG["DISABLE_ENTERPRISE_LOGIN"] = True



ACCOUNT_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/account/"
MFE_CONFIG["ACCOUNT_SETTINGS_URL"] = ACCOUNT_MICROFRONTEND_URL


MFE_CONFIG["ENABLE_ASSETS_PAGE"] = "true"
MFE_CONFIG["ENABLE_HOME_PAGE_COURSE_API_V2"] = "true"
MFE_CONFIG["ENABLE_PROGRESS_GRAPH_SETTINGS"] = "true"
MFE_CONFIG["ENABLE_TAGGING_TAXONOMY_PAGES"] = "true"
MFE_CONFIG["ENABLE_UNIT_PAGE"] = "true"
MFE_CONFIG["MEILISEARCH_ENABLED"] = "true"
MFE_CONFIG["ENABLE_NEW_EDITOR_PAGES"] = True
MFE_CONFIG["ENABLE_PROGRESS_GRAPH_SETTINGS"] = True
MFE_CONFIG["COURSE_AUTHORING_MICROFRONTEND_URL"] = "https://staging.teak.talentsprint.com/course-authoring"



DISCUSSIONS_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/discussions"
MFE_CONFIG["DISCUSSIONS_MFE_BASE_URL"] = DISCUSSIONS_MICROFRONTEND_URL
DISCUSSIONS_MFE_FEEDBACK_URL = None



WRITABLE_GRADEBOOK_URL = "https://staging.teak.talentsprint.com/gradebook"
MFE_CONFIG["WRITABLE_GRADEBOOK_URL"] = WRITABLE_GRADEBOOK_URL


LEARNER_HOME_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/learner-dashboard/"
MFE_CONFIG["LEARNER_HOME_MICROFRONTEND_URL"] = LEARNER_HOME_MICROFRONTEND_URL



LEARNING_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/learning"
MFE_CONFIG["LEARNING_MICROFRONTEND_URL"] = LEARNING_MICROFRONTEND_URL
MFE_CONFIG["LEARNING_BASE_URL"] = "https://staging.teak.talentsprint.com/learning"

CUSTOM_ADMIN_DASHBOARD_URL = "https://staging.teak.talentsprint.com/cfad/"
#MFE_CONFIG["CUSTOM_ADMIN_DASHBOARD_URL"] = CUSTOM_ADMIN_DASHBOARD_URL

ORA_GRADING_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/ora-grading"
MFE_CONFIG["ORA_GRADING_MICROFRONTEND_URL"] = ORA_GRADING_MICROFRONTEND_URL



PROFILE_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/profile/u/"
MFE_CONFIG["ACCOUNT_PROFILE_URL"] = "https://staging.teak.talentsprint.com/profile"



COMMUNICATIONS_MICROFRONTEND_URL = "https://staging.teak.talentsprint.com/communications"
MFE_CONFIG["SCHEDULE_EMAIL_SECTION"] = False

CSRF_TRUSTED_ORIGINS.append("https://staging.teak.talentsprint.com")
CORS_ORIGIN_WHITELIST.append("https://talentsprint.com")

ALLOWED_HOSTS.append("staging.teak.talentsprint.com")
LOGIN_REDIRECT_WHITELIST.append("staging.teak.talentsprint.com")
CORS_ORIGIN_WHITELIST.append("https://staging.teak.talentsprint.com")
CSRF_TRUSTED_ORIGINS.append("https://staging.teak.talentsprint.com")

LOGIN_REDIRECT_WHITELIST.append("studio.staging.teak.talentsprint.com")
CORS_ORIGIN_WHITELIST.append("https://studio.staging.teak.talentsprint.com")
CSRF_TRUSTED_ORIGINS.append("https://studio.staging.teak.talentsprint.com")

ALLOWED_HOSTS.append("notes.staging.teak.talentsprint.com")
LOGIN_REDIRECT_WHITELIST.append("notes.staging.teak.talentsprint.com")
CORS_ORIGIN_WHITELIST.append("https://notes.staging.teak.talentsprint.com")
CSRF_TRUSTED_ORIGINS.append("https://notes.staging.teak.talentsprint.com")

EDXNOTES_PUBLIC_API = "https://notes.staging.teak.talentsprint.com/api/v1"
EDXNOTES_INTERNAL_API = "http://notes:8000/api/v1"

MFE_CONFIG["LOGO_URL"] = "https://static.talentsprint.com/iitk-logo.png"
MFE_CONFIG["LOGO_TRADEMARK_URL"] = "https://static.talentsprint.com/ipearl.png"
MFE_CONFIG["LOGO_WHITE_URL"] = "https://static.talentsprint.com/iitk-logo.png"
MFE_CONFIG["FAVICON_URL"] = "https://static.talentsprint.com/favicon.ico"

#L360 LAST LOGIN SYNC
LAST_LOGIN_L360_SYNC = {
        "API_URL" : "https://staging.learner360.talentsprint.com/api/SyncStudentDataV1",
        "API_ACCESS_KEY" : "9670a5574c59bc7ce9f87cc302801b593682bc9dae1510455607fc296d413fdf"
        }
#L360_SESSION_COOKIE
L360_SESSION_COOKIE_CONFIG = {
        "authDB" : "staging_qa",
        "authLogin" : "learner360+api@talentsprint.com",
        "authPassword" : "2071b1dadf5ee0f2d796bde62d79d320f675ca47fed18541201829424c350c9f",
        "API_URL" : "https://staging.learner360.talentsprint.com/web/session/authenticate"
        }

#QUICKLINKS CACHE TIMEOUT
QUICKLINKS_CACHE_TIMEOUT_IN_SECONDS = 300
ALLOWED_IPS = ["88.80.190.37"]

#PENDING_SUBMISSION_DETAILS_APIS
PENDING_SUBMISSION_DETAILS_API_URLS = {
        "GET_LEAD_DETAILS_API_URL":"https://staging.dashboard-backend.talentsprint.com/forms/get_lead_details",
        "OAUTH_TOKEN_URL":"https://staging.dashboard-backend.talentsprint.com/forms/v1/oauth2/generate"
        }


