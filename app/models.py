import logging
from django.db import models
from django.utils.text import slugify

logger = logging.getLogger(__name__)


class SiteSettings(models.Model):
    tagline = models.CharField(max_length=200, default="Clinical Psychology", blank=True)
    logo_image = models.ImageField(upload_to="site/logos/", blank=True, null=True)
    logo_alt = models.CharField(max_length=150, default="Sharp Perceptions Logo", blank=True)
    meta_description = models.TextField(
        default="Dedicated clinical care for your well-being. Sharp Perceptions helps individuals and communities heal, sharpen their perceptions, and find balance.",
        blank=True,
    )
    hero_title = models.CharField(
        max_length=200, default="Dedicated Clinical Care For Your Well-Being", blank=True
    )
    hero_subtext = models.TextField(
        default="To enable individuals and their communities to heal, sharpen their perceptions, and achieve balance between duty and pleasure, ultimately fostering lasting well-being and fulfillment.",
        blank=True,
    )
    hero_image = models.ImageField(upload_to="site/hero/", blank=True, null=True)
    hero_image_alt = models.CharField(
        max_length=200, default="Sharp Perceptions clinical psychology practice", blank=True
    )
    excellence_title = models.CharField(
        max_length=200, default="Compassionate Care, Proven Clinical Excellence", blank=True
    )
    excellence_body_one = models.TextField(blank=True)
    excellence_body_two = models.TextField(blank=True)
    faq_heading = models.CharField(
        max_length=150, default="Frequently Asked Questions", blank=True
    )
    about_meta_description = models.TextField(
        default="Sharp Perceptions is a Nairobi-based clinical psychology practice. Learn how we work and meet founder Brenda Sharp.",
        blank=True,
    )
    about_hero_title = models.CharField(max_length=150, default="About Us", blank=True)
    about_hero_subtext = models.TextField(blank=True)
    about_intro_title = models.CharField(
        max_length=200, default="Care That Begins With Listening", blank=True
    )
    about_intro_text = models.TextField(blank=True)
    about_pillars_sr_title = models.CharField(
        max_length=200,
        default="How we help, how the practice works, and what we do",
        blank=True,
    )
    brenda_title = models.CharField(max_length=150, default="Meet Brenda Sharp", blank=True)
    brenda_tagline = models.CharField(
        max_length=255,
        default="Founder of Sharp Perceptions · Licensed Psychologist · University of Nairobi",
        blank=True,
    )
    brenda_image = models.ImageField(upload_to="site/about/", blank=True, null=True)
    brenda_image_alt = models.CharField(
        max_length=200, default="Brenda Sharp, founder of Sharp Perceptions", blank=True
    )
    brenda_copy_one = models.TextField(blank=True)
    brenda_copy_two = models.TextField(blank=True)
    brenda_copy_three = models.TextField(blank=True)
    services_meta_description = models.TextField(
        default="Evidence-based therapy in Nairobi and online. Sessions from one hour to structured multi-week programmes. Transparent pricing.",
        blank=True,
    )
    services_hero_title = models.CharField(max_length=150, default="Our Services", blank=True)
    services_hero_subtext = models.TextField(blank=True)
    services_section_title = models.CharField(
        max_length=150, default="Services & Pricing", blank=True
    )
    services_table_caption = models.CharField(
        max_length=255,
        default="Sharp Perceptions services, with duration and pricing for each.",
        blank=True,
    )
    services_col_service_label = models.CharField(
        max_length=80, default="Service", blank=True
    )
    services_col_duration_label = models.CharField(
        max_length=80, default="Duration", blank=True
    )
    services_col_price_label = models.CharField(
        max_length=80, default="Pricing", blank=True
    )
    services_details_sr_title = models.CharField(
        max_length=150, default="Service details", blank=True
    )
    resources_meta_description = models.TextField(
        default="Crisis support lines, recommended reading and trusted organisations from Sharp Perceptions.",
        blank=True,
    )
    resources_page_title = models.CharField(
        max_length=200, default="Support, reading and tools", blank=True
    )
    resources_page_intro = models.TextField(blank=True)
    contact_meta_description = models.TextField(
        default="Book a session with Sharp Perceptions. Choose your services and share how to reach you.",
        blank=True,
    )
    contact_services_heading = models.CharField(
        max_length=200,
        default="Which services are you interested in?",
        blank=True,
    )
    contact_services_note = models.CharField(
        max_length=200,
        default="Select at least one to continue.",
        blank=True,
    )
    contact_reach_heading = models.CharField(
        max_length=200,
        default="How should we reach you?",
        blank=True,
    )
    contact_phone_label = models.CharField(
        max_length=100, default="Phone number", blank=True
    )
    contact_phone_placeholder = models.CharField(
        max_length=100, default="+254 7XX XXX XXX", blank=True
    )
    contact_email_label = models.CharField(
        max_length=100, default="Email address", blank=True
    )
    contact_email_placeholder = models.CharField(
        max_length=100, default="name@example.com", blank=True
    )
    contact_submit_label = models.CharField(
        max_length=100, default="Submit request", blank=True
    )
    contact_confirmation_heading = models.CharField(
        max_length=150, default="Request received", blank=True
    )
    contact_confirmation_followup = models.TextField(
        default="We will reach out within one working day. For urgent support, call",
        blank=True,
    )
    phone_display = models.CharField(max_length=50, default="+254 722 178 177", blank=True)
    phone_link = models.CharField(max_length=50, default="+254722178177", blank=True)
    email = models.EmailField(default="hello@sharpperceptions.co.ke", blank=True)
    location = models.CharField(max_length=120, default="Nairobi, Kenya", blank=True)
    hours = models.CharField(max_length=120, default="Mon–Fri, 9am–5pm EAT", blank=True)
    whatsapp_number = models.CharField(max_length=30, default="254722178177", blank=True)
    copyright_text = models.CharField(
        max_length=150, default="© 2026 Sharp Perceptions. All rights reserved.", blank=True
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self) -> str:
        return "Sharp Perceptions Settings"


class CredentialLogo(models.Model):
    site_settings = models.ForeignKey(
        SiteSettings,
        on_delete=models.CASCADE,
        related_name="credential_logos",
        blank=True,
        null=True,
    )
    image = models.ImageField(upload_to="site/credentials/", blank=True, null=True)
    alt_text = models.CharField(max_length=150, blank=True)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.alt_text or f"Credential Logo {self.pk}"


class Testimonial(models.Model):
    quote = models.TextField(blank=True)
    author_name = models.CharField(max_length=100, blank=True)
    author_role = models.CharField(max_length=120, blank=True)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return f"{self.author_name} ({self.author_role})".strip() or f"Testimonial {self.pk}"


class FAQItem(models.Model):
    question = models.CharField(max_length=255, blank=True)
    answer = models.TextField(blank=True)
    slug = models.SlugField(max_length=260, unique=True, blank=True, null=True)
    is_open_by_default = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "FAQ Item"
        verbose_name_plural = "FAQ Items"

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            source_text = self.question or f"faq-item-{self.pk or 'new'}"
            base_slug = slugify(source_text)[:240] or "faq-item"
            candidate = base_slug
            counter = 1
            while FAQItem.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.question or f"FAQ Item {self.pk}"


class AboutPillar(models.Model):
    title = models.CharField(max_length=150, blank=True)
    icon_class = models.CharField(max_length=80, default="bi-heart-pulse", blank=True)
    description = models.TextField(blank=True)
    is_ordered_steps = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.title or f"About Pillar {self.pk}"


class AboutPillarItem(models.Model):
    pillar = models.ForeignKey(
        AboutPillar,
        on_delete=models.CASCADE,
        related_name="items",
        blank=True,
        null=True,
    )
    lead_text = models.CharField(max_length=150, blank=True)
    body_text = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.lead_text or self.body_text[:60] or f"Pillar Item {self.pk}"


class Service(models.Model):
    ROW_STYLE_CHOICES = [
        ("default", "Default"),
        ("accent", "Accent"),
        ("highlight", "Highlight"),
        ("muted", "Muted"),
    ]

    name = models.CharField(max_length=150, blank=True)
    slug = models.SlugField(max_length=180, unique=True, blank=True, null=True)
    duration = models.CharField(max_length=100, blank=True)
    pricing = models.CharField(max_length=100, blank=True)
    row_style = models.CharField(
        max_length=20, choices=ROW_STYLE_CHOICES, default="default", blank=True
    )
    summary_one = models.TextField(blank=True)
    summary_two = models.TextField(blank=True)
    practical_lead = models.CharField(
        max_length=120, default="Practical details.", blank=True
    )
    practical_details = models.TextField(blank=True)
    is_open_by_default = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            source_text = self.name or f"service-{self.pk or 'new'}"
            base_slug = slugify(source_text)[:160] or "service"
            candidate = base_slug
            counter = 1
            while Service.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name or f"Service {self.pk}"


class RecommendedReading(models.Model):
    title = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    url = models.URLField(max_length=500, blank=True)
    open_in_new_tab = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Recommended Reading"
        verbose_name_plural = "Recommended Reading"

    def __str__(self) -> str:
        return self.title or f"Recommended Reading {self.pk}"


class BookingRequest(models.Model):
    services = models.ManyToManyField(Service, related_name="booking_requests", blank=True)
    service_names_snapshot = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self) -> str:
        contact_info = self.email or self.phone or f"Booking #{self.pk}"
        return f"{contact_info} ({self.created_at:%Y-%m-%d})"
