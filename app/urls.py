from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path
from .sitemaps import StaticViewSitemap
from .views import (
    about_view,
    booking_submit_view,
    contact_view,
    index_view,
    privacy_policy_view,
    resources_view,
    services_view,
    robots_txt_view,
)

sitemaps = {
    "static": StaticViewSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", index_view, name="index"),
    path("about/", about_view, name="about"),
    path("services/", services_view, name="services"),
    path("resources/", resources_view, name="resources"),
    path("contact/", contact_view, name="contact"),
    path("contact/submit/", booking_submit_view, name="booking_submit"),
    path("privacy-policy/", privacy_policy_view, name="privacy_policy"),
    path("robots.txt", robots_txt_view, name="robots_txt"),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]