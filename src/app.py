import logging.config

from config import get_logging_config, get_settings
from enums import Stage
from sentry_config import init_sentry
from webapp.create_app import create_app

logging_config = get_logging_config(__name__)
logging.config.dictConfig(logging_config)
logger = logging.getLogger()
settings = get_settings()

if settings.SENTRY_FASTAPI_DSN and settings.STAGE == Stage.PROD:
    init_sentry(settings.SENTRY_FASTAPI_DSN.get_secret_value())

app = create_app()
logger.info("webapp started")
