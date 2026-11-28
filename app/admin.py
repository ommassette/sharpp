import logging
from django.contrib import admin
from .models import (
    AboutPillar,
    AboutPillarItem,
    CredentialLogo,
    FAQItem,
    RecommendedReading,
    Service,
    SiteSettings,
    Testimonial,
    BookingRequest,
)

logger = logging.getLogger(__name__)


class CredentialLogoInline(admin.TabularInline):
    model = CredentialLogo
    extra = 1
    fields = ("image", "alt_text", "sort_order", "is_active")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    inlines = [CredentialLogoInline]
    fieldsets = (
        (
            "Brand & SEO",
            {
                "fields": (
                    "tagline",
                    "logo_image",
                    "logo_alt",
                    "meta_description",
                )
            },
        ),
        (
            "Home Hero & Excellence",
            {
                "fields": (
                    "hero_title",
                    "hero_subtext",
                    "hero_image",
                    "hero_image_alt",
                    "excellence_title",
                    "excellence_body_one",
                    "excellence_body_two",
                )
            },
        ),
        ("FAQ Section", {"fields": ("faq_heading",)}),
        (
            "About Page",
            {
                "fields": (
                    "about_meta_description",
                    "about_hero_title",
                    "about_hero_subtext",
                    "about_intro_title",
                    "about_intro_text",
                    "about_pillars_sr_title",
                    "brenda_title",
                    "brenda_tagline",
                    "brenda_image",
                    "brenda_image_alt",
                    "brenda_copy_one",
                    "brenda_copy_two",
                    "brenda_copy_three",
                )
            },
        ),
        (
            "Services Page",
            {
                "fields": (
                    "services_meta_description",
                    "services_hero_title",
                    "services_hero_subtext",
                    "services_section_title",
                    "services_table_caption",
                    "services_col_service_label",
                    "services_col_duration_label",
                    "services_col_price_label",
                    "services_details_sr_title",
                )
            },
        ),
        (
            "Resources Page",
            {
                "fields": (
                    "resources_meta_description",
                    "resources_page_title",
                    "resources_page_intro",
                )
            },
        ),
        (
            "Contact & Footer",
            {
                "fields": (
                    "phone_display",
                    "phone_link",
                    "email",
                    "location",
                    "hours",
                    "whatsapp_number",
                    "copyright_text",
                )
            },
        ),
    )

    def has_add_permission(self, request) -> bool:
        if SiteSettings.objects.exists():
            return False
        return super().has_add_permission(request)


class AboutPillarItemInline(admin.TabularInline):
    model = AboutPillarItem
    extra = 1
    fields = ("lead_text", "body_text", "sort_order", "is_active")


@admin.register(AboutPillar)
class AboutPillarAdmin(admin.ModelAdmin):
    inlines = [AboutPillarItemInline]
    list_display = ("title", "is_ordered_steps", "sort_order", "is_active")
    list_editable = ("is_ordered_steps", "sort_order", "is_active")
    search_fields = ("title", "description")
    list_filter = ("is_active", "is_ordered_steps")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "duration",
        "pricing",
        "row_style",
        "is_open_by_default",
        "sort_order",
        "is_active",
    )
    list_editable = (
        "duration",
        "pricing",
        "row_style",
        "is_open_by_default",
        "sort_order",
        "is_active",
    )
    search_fields = ("name", "duration", "pricing", "summary_one", "practical_details")
    list_filter = ("is_active", "row_style", "is_open_by_default")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(RecommendedReading)
class RecommendedReadingAdmin(admin.ModelAdmin):
    list_display = ("title", "url", "open_in_new_tab", "sort_order", "is_active")
    list_editable = ("open_in_new_tab", "sort_order", "is_active")
    search_fields = ("title", "description", "url")
    list_filter = ("is_active", "open_in_new_tab")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "author_role", "sort_order", "is_active")
    list_editable = ("sort_order", "is_active")
    search_fields = ("author_name", "author_role", "quote")
    list_filter = ("is_active",)


@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ("question", "is_open_by_default", "sort_order", "is_active")
    list_editable = ("is_open_by_default", "sort_order", "is_active")
    search_fields = ("question", "answer")
    list_filter = ("is_active", "is_open_by_default")
    prepopulated_fields = {"slug": ("question",)}


@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "service_names_snapshot", "phone", "email", "created_at")
    search_fields = ("service_names_snapshot", "phone", "email")
    list_filter = ("created_at",)
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)