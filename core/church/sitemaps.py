from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'weekly'

    def items(self):
        return ['login', 'home', 'member_list', 'global_dashboard']

    def location(self, item):
        return reverse(item)
