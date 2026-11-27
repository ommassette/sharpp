import logging
import re
from django.db.models import Prefetch
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.cache import cache_page
from django.views.decorators.http import require_http_methods, require_POST
from .models import (
    AboutPillar,
    AboutPillarItem,
    BookingRequest,
    CredentialLogo,
    FAQItem,
    RecommendedReading,
    Service,
    SiteSettings,
    Testimonial,
)

logger = logging.getLogger(__name__)

PHONE_RE = re.compile(r"^[+0-9()\s-]{7,}$")
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


@cache_page(60 * 15)
@require_http_methods(["GET"])
def index_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.prefetch_related("credential_logos").first()
    if site_settings:
        logos = list(
            site_settings.credential_logos.filter(is_active=True).order_by(
                "sort_order", "id"
            )
        )
    else:
        logos = list(
            CredentialLogo.objects.select_related("site_settings")
            .filter(is_active=True)
            .order_by("sort_order", "id")
        )

    testimonials = list(
        Testimonial.objects.filter(is_active=True).order_by("sort_order", "id")
    )
    faqs = list(FAQItem.objects.filter(is_active=True).order_by("sort_order", "id"))

    context = {
        "site_settings": site_settings,
        "credential_logos": logos,
        "testimonials": testimonials,
        "faqs": faqs,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "index.html", context)


@cache_page(60 * 15)
@require_http_methods(["GET"])
def about_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.first()
    active_items_qs = AboutPillarItem.objects.filter(is_active=True).order_by(
        "sort_order", "id"
    )
    pillars = list(
        AboutPillar.objects.filter(is_active=True)
        .prefetch_related(Prefetch("items", queryset=active_items_qs, to_attr="active_items"))
        .order_by("sort_order", "id")
    )
    context = {
        "site_settings": site_settings,
        "pillars": pillars,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "about.html", context)


@cache_page(60 * 15)
@require_http_methods(["GET"])
def services_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.first()
    services = list(
        Service.objects.filter(is_active=True).order_by("sort_order", "id")
    )
    context = {
        "site_settings": site_settings,
        "services": services,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "services.html", context)


@cache_page(60 * 15)
@require_http_methods(["GET"])
def resources_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.first()
    readings = list(
        RecommendedReading.objects.filter(is_active=True).order_by("sort_order", "id")
    )
    context = {
        "site_settings": site_settings,
        "readings": readings,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "resources.html", context)


@require_http_methods(["GET"])
def contact_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.first()
    services = list(
        Service.objects.filter(is_active=True).order_by("sort_order", "id")
    )
    context = {
        "site_settings": site_settings,
        "services": services,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "contact.html", context)


@require_POST
def booking_submit_view(request: HttpRequest) -> JsonResponse:
    selected_ids = request.POST.getlist("service_id")
    selected_names = [s.strip() for s in request.POST.getlist("service") if s.strip()]
    phone = request.POST.get("phone", "").strip()
    email = request.POST.get("email", "").strip()

    service_objs = list(Service.objects.filter(pk__in=selected_ids, is_active=True))
    if service_objs and not selected_names:
        selected_names = [obj.name for obj in service_objs if obj.name]

    if not selected_names and not service_objs:
        return JsonResponse(
            {"ok": False, "error": "Select at least one service to continue."},
            status=400,
        )

    if not phone and not email:
        return JsonResponse(
            {"ok": False, "error": "Enter a phone number, an email address, or both."},
            status=400,
        )

    if phone and not PHONE_RE.match(phone):
        return JsonResponse(
            {"ok": False, "error": "Enter a valid phone number."},
            status=400,
        )

    if email and not EMAIL_RE.match(email):
        return JsonResponse(
            {"ok": False, "error": "Enter a valid email address."},
            status=400,
        )

    snapshot = ", ".join(selected_names)
    booking = BookingRequest.objects.create(
        service_names_snapshot=snapshot,
        phone=phone,
        email=email,
    )
    if service_objs:
        booking.services.set(service_objs)

    logger.info("Created BookingRequest #%s for %s", booking.pk, snapshot)
    contacts = " · ".join([c for c in (phone, email) if c])
    return JsonResponse(
        {
            "ok": True,
            "summary": f"{snapshot} — we will reach out via {contacts}.",
        }
    )


@cache_page(60 * 15)
@require_http_methods(["GET"])
def privacy_policy_view(request: HttpRequest) -> HttpResponse:
    site_settings = SiteSettings.objects.first()
    context = {
        "site_settings": site_settings,
        "canonical_url": request.build_absolute_uri(request.path),
    }
    return render(request, "privacy_policy.html", context)


@cache_page(60 * 15)
@require_http_methods(["GET"])
def robots_txt_view(request: HttpRequest) -> HttpResponse:
    return render(request, "robots.txt", content_type="text/plain; charset=utf-8")