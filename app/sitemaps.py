from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self) -> list[str]:
        return ["index", "about", "services", "resources", "contact", "privacy_policy"]

    def location(self, item: str) -> str:
        return reverse(item)