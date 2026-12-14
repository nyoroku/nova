from django.views.generic import TemplateView
from tours.models import Tour
from partners.models import HotelPartner
from stays.models import AccommodationProperty
from packages.models import Package
from content.models import Captain, QuestionAnswer, Testimonial, GuideArticle, ReviewSnapshot
from .models import SiteSettings, BusinessFact, ExternalFee
from tours.pricing import valid_on
from django.utils import timezone

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        settings_obj = SiteSettings.get_solo()
        context['settings'] = settings_obj
        context['featured_tours'] = Tour.objects.published().order_by('order')[:4]
        context['all_tours'] = Tour.objects.published().order_by('order')
        context['hotel_partners'] = HotelPartner.objects.filter(is_active=True).select_related('access_info').prefetch_related('service_points')[:6]
        context['featured_stays'] = AccommodationProperty.objects.filter(is_active=True).order_by('order')[:3]
        context['featured_packages'] = Package.objects.filter(is_active=True).order_by('order')[:3]
        context['captain'] = Captain.objects.filter(is_active=True, verified_at__isnull=False).exclude(verification_evidence='').first()
        context['captains'] = Captain.objects.filter(is_active=True, verified_at__isnull=False).exclude(verification_evidence='').order_by('order')
        context['testimonials'] = Testimonial.objects.filter(is_active=True).exclude(verification_evidence='')[:6]
        context['quick_faqs'] = QuestionAnswer.objects.filter(is_active=True).order_by('order')[:8]
        # Primary search-intent guide articles for 'boat rides naivasha'
        primary_slugs = [
            'lake-naivasha-boat-ride-price-guide',
            'best-boat-rides-naivasha-operator-comparison',
            'lake-naivasha-boat-ride-and-crescent-island-guide',
            'lake-naivasha-boat-timing-sunrise-midday-sunset',
            'lake-naivasha-boat-ride-review-2026',
            'direct-hotel-jetty-boat-departures-lake-naivasha-resort-guide',
        ]
        guides_dict = {g.slug: g for g in GuideArticle.objects.filter(slug__in=primary_slugs, is_active=True)}
        ordered_guides = [guides_dict[s] for s in primary_slugs if s in guides_dict]
        if len(ordered_guides) < 6:
            remaining = list(GuideArticle.objects.filter(is_active=True).exclude(slug__in=primary_slugs).order_by('-published_at')[:6 - len(ordered_guides)])
            ordered_guides.extend(remaining)

        context['featured_guides'] = ordered_guides
        context['latest_notes'] = ordered_guides
        context['total_guide_count'] = GuideArticle.objects.filter(is_active=True).count()
        context['review_snapshot'] = ReviewSnapshot.objects.filter(is_current=True).exclude(verification_evidence='').exclude(source_url='').first()
        context['business_facts'] = BusinessFact.objects.filter(active=True)
        context['crescent_tour'] = Tour.objects.published().filter(slug='crescent-island').first()
        context['crescent_fees'] = valid_on(
            ExternalFee.objects.filter(provider_name__icontains='Crescent'),
            timezone.localdate(),
        ).order_by('id')
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['captains'] = Captain.objects.filter(is_active=True, verified_at__isnull=False).exclude(verification_evidence='').order_by('order')
        return context


class PricesView(TemplateView):
    template_name = 'core/prices.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSettings.get_solo()
        context['tours'] = Tour.objects.published().prefetch_related('rates__option').order_by('order')
        context['packages'] = Package.objects.filter(is_active=True).order_by('order')
        from partners.models import HotelAccess
        context['crescent_fees'] = ExternalFee.objects.filter(
            is_active=True,
            provider_name__icontains='Crescent'
        ).order_by('id')
        context['all_external_fees'] = valid_on(ExternalFee.objects.all(), timezone.localdate()).order_by('provider_name', 'visitor_type')
        context['hotel_accesses'] = HotelAccess.objects.filter(is_published=True).select_related('property').order_by('property__order', 'property__name')
        context['review_snapshot'] = ReviewSnapshot.objects.filter(is_current=True).exclude(verification_evidence='').exclude(source_url='').first()
        context['business_facts'] = BusinessFact.objects.filter(active=True)
        context['crescent_tour'] = Tour.objects.published().filter(slug='crescent-island').first()
        context['crescent_fees'] = valid_on(
            ExternalFee.objects.filter(provider_name__icontains='Crescent'),
            timezone.localdate(),
        ).order_by('id')
        return context


class PlanNaivashaView(TemplateView):
    template_name = 'core/plan_naivasha.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['planning_articles'] = GuideArticle.objects.filter(is_active=True).order_by('-published_at')
        return context

class ContactView(TemplateView):
    template_name = 'core/contact.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSettings.get_solo()
        context['business_facts'] = BusinessFact.objects.filter(active=True)
        return context


class SitemapView(TemplateView):
    template_name = 'core/sitemap.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tours'] = Tour.objects.published().order_by('order')
        context['hotels'] = HotelPartner.objects.filter(
            is_active=True, marketing_permission=True, public_page_enabled=True
        )
        context['stays'] = AccommodationProperty.objects.filter(is_active=True).order_by('order')
        context['packages'] = Package.objects.filter(is_active=True).order_by('order')
        context['guides'] = GuideArticle.objects.filter(is_active=True).order_by('-published_at')
        context['faqs'] = QuestionAnswer.objects.filter(is_active=True).order_by('order')[:10]
        return context
