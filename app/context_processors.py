import logging
from django.http import HttpRequest
from .models import SiteSettings

logger = logging.getLogger(__name__)


def site_settings_context(request: HttpRequest) -> dict:
    settings_obj = SiteSettings.objects.prefetch_related("credential_logos").first()
    if settings_obj is None:
        logger.warning("SiteSettings record is missing in database.")
    return {"site_settings": settings_obj}