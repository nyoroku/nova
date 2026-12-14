from datetime import date
from decimal import Decimal
from django.db import migrations


def forwards(apps, schema_editor):
    Tour = apps.get_model('tours', 'Tour')
    ExperienceRate = apps.get_model('tours', 'ExperienceRate')
    TourPriceTier = apps.get_model('tours', 'TourPriceTier')
    ActivityDetail = apps.get_model('tours', 'ActivityDetail')
    ItineraryStep = apps.get_model('tours', 'ItineraryStep')

    today = date(2026, 12, 14)

    # 1. Update any KES 1,500 boat ride rate / price tier to KES 2,500
    ExperienceRate.objects.filter(currency='KES', amount=Decimal('1500.00')).update(
        amount=Decimal('2500.00'),
        verified_at=today,
    )
    TourPriceTier.objects.filter(currency='KES', amount=Decimal('1500.00')).update(
        amount=Decimal('2500.00'),
    )

    # 2. Sharply differentiate the KES 6,500 Crescent Island experience vs. KES 7,500 Hippo & Bird Safari
    crescent = Tour.objects.filter(slug='crescent-island').first()
    if crescent:
        crescent.summary = (
            'Private return boat crossing to Crescent Island Game Sanctuary so you can step ashore and walk '
            'among wild giraffes and zebras while your Nova captain waits on standby. Sanctuary gate fees paid separately.'
        )
        crescent.direct_answer = (
            'Cross Lake Naivasha by private boat (KES 6,500 per boat, up to 7 guests) and disembark on '
            'Crescent Island Game Sanctuary for a predator-free walking safari alongside wild giraffes, zebras, '
            'waterbucks, and wildebeests. Your Nova captain remains on standby for your flexible return crossing. '
            '2026 Crescent Island gate admission (Citizen KES 800, Resident KES 1,100, Non-Resident KES 4,000 / USD 33) '
            'is paid separately at the sanctuary gate.'
        )
        crescent.best_for = 'Island Landing & Walking Safari • Families, couples, day-trippers'
        crescent.body = (
            'Crescent Island Boat Ride & Walking Safari is Lake Naivasha’s signature boat-and-foot sanctuary outing. '
            'Unlike a water-only wildlife cruise, this trip lands directly at Crescent Island’s western jetty so your '
            'group can step ashore and walk freely among wild giraffes, Burchell’s zebras, waterbucks, impalas, and '
            'wildebeests with no big-cat predators on the sanctuary.\n\n'
            'Nova’s KES 6,500 private boat rate covers up to 7 guests for both the outbound and return lake crossings '
            'plus dedicated captain standby while you explore the island (typically 1.5 to 2 hours on foot). '
            'Crescent Island Game Sanctuary gate admission is a separate third-party conservation fee paid directly '
            'upon arrival at the island gate.'
        )
        crescent.save(update_fields=['summary', 'direct_answer', 'best_for', 'body'])

        ActivityDetail.objects.filter(tour=crescent).delete()
        crescent_details = [
            ('HIGHLIGHT', 'Boat crossing + on-foot walking safari on predator-free Crescent Island', 1),
            ('HIGHLIGHT', 'Walk beside wild giraffes, zebras, waterbucks, and gazelles on land', 2),
            ('HIGHLIGHT', 'Dedicated Nova captain waits on standby at the island jetty for your return', 3),
            ('HIGHLIGHT', 'Hippo & waterbird spotting during both outbound and return lake crossings', 4),
            ('INCLUDED', 'Private return boat transfer (up to 7 guests) to Crescent Island western jetty', 1),
            ('INCLUDED', 'Dedicated local Nova captain on standby during your 1.5–2 hour island walk', 2),
            ('INCLUDED', 'Fitted adult and child marine life jackets and pre-boarding safety briefing', 3),
            ('INCLUDED', 'Fuel for both crossings and a scenic shoreline wildlife loop', 4),
            ('EXCLUDED', 'Crescent Island 2026 sanctuary gate fee (Citizen KES 800, Resident KES 1,100, Non-Resident KES 4,000 / USD 33 — paid at island gate)', 1),
            ('EXCLUDED', 'Optional on-island walking guide tip, snacks, and drinks', 2),
            ('EXCLUDED', 'Hotel jetty positioning or road transfer unless separately confirmed', 3),
        ]
        for kind, text, order in crescent_details:
            ActivityDetail.objects.create(tour=crescent, kind=kind, text=text, order=order)

        ItineraryStep.objects.filter(tour=crescent).delete()
        crescent_steps = [
            (1, 'Karagita Base Boarding & Life-Jacket Briefing', 'Meet your Nova captain, get fitted with adult or child life jackets, and review your island return schedule.'),
            (2, 'Scenic Crossing Across Lake Naivasha', 'Cruise past shoreline papyrus beds and hippo resting bays en route to Crescent Island’s western landing jetty.'),
            (3, 'On-Foot Crescent Island Walking Safari (1.5–2 Hours)', 'Pay sanctuary admission at the gate and explore the crater-rim sanctuary on foot beside wild giraffes, zebras, and antelopes while your boat waits on standby.'),
            (4, 'Flexible Return Boat Transfer', 'Re-board your waiting Nova vessel for a relaxed return crossing back to Karagita Base or your arranged hotel jetty.'),
        ]
        for order, title, desc in crescent_steps:
            ItineraryStep.objects.create(tour=crescent, order=order, title=title, description=desc)

    hippo = Tour.objects.filter(slug='hippo-bird-safari').first()
    if hippo:
        hippo.summary = (
            'Stay on the water for a full 2-hour deep wildlife boat safari—gliding into quiet papyrus coves for '
            'resident hippo pods, African fish eagles, kingfishers, and pelicans. Zero extra island gate fees.'
        )
        hippo.direct_answer = (
            'Spend 2 uninterrupted hours on Lake Naivasha (KES 7,500 per private boat, up to 7 guests) with zero '
            'additional sanctuary gate fees. Unlike the Crescent Island landing transfer, this water-only expedition '
            'tracks resident hippo pods in sheltered papyrus bays, submerged acacia bird roosts, and African fish '
            'eagle hunting channels with unhurried positioning for wildlife viewing and photography.'
        )
        hippo.best_for = 'Water-Only Wildlife Safari (No Gate Fee) • Birders & photographers'
        hippo.body = (
            'Lake Naivasha Hippo & Bird Safari is a dedicated 2-hour, 100% on-water wildlife expedition—ideal for '
            'travellers who want extended time cruising deep lake habitats without paying separate island gate fees.\n\n'
            'Because you remain aboard your private boat for the entire 120 minutes, your Nova captain can venture '
            'well beyond standard 1-hour loops into secluded papyrus lagoons, resident hippo pod territories '
            '(maintaining strict safe viewing buffers), cormorant and heron colonies, and active African fish eagle '
            'perches. Wildlife is wild, so exact sightings vary daily with weather and lake levels.'
        )
        hippo.save(update_fields=['summary', 'direct_answer', 'best_for', 'body'])

        ActivityDetail.objects.filter(tour=hippo).delete()
        hippo_details = [
            ('HIGHLIGHT', 'Full 2 continuous hours on the water — no extra island or park gate fees', 1),
            ('HIGHLIGHT', 'Deep papyrus-bay navigation to observe resident Lake Naivasha hippo pods safely', 2),
            ('HIGHLIGHT', 'Focused birding stops for African fish eagles, kingfishers, pelicans & Goliath herons', 3),
            ('HIGHLIGHT', 'Extended outer-lake wildlife routing far beyond standard 1-hour circuits', 4),
            ('INCLUDED', '2 full hours of private on-water wildlife boat charter (up to 7 guests)', 1),
            ('INCLUDED', 'Experienced local wildlife & bird-spotting Nova captain', 2),
            ('INCLUDED', 'Fitted marine life jackets for every guest & hippo-buffer safety briefing', 3),
            ('INCLUDED', 'Extended fuel allowance covering deep-bay wildlife and birding corridors', 4),
            ('EXCLUDED', 'Crescent Island disembarkation or sanctuary gate fee (this is a dedicated water-only safari)', 1),
            ('EXCLUDED', 'Binoculars, cameras, refreshments, and optional crew gratuities', 2),
            ('EXCLUDED', 'Hotel jetty positioning or road transfer unless separately arranged', 3),
        ]
        for kind, text, order in hippo_details:
            ActivityDetail.objects.create(tour=hippo, kind=kind, text=text, order=order)

        ItineraryStep.objects.filter(tour=hippo).delete()
        hippo_steps = [
            (1, 'Safety Briefing & Wildlife Route Planning', 'Board at Karagita Base (or confirmed hotel jetty), fit life jackets, and align on morning or afternoon wind and wildlife conditions.'),
            (2, 'Resident Hippo Pod Lagoons', 'Ease into shallow papyrus channels at low engine speed to watch Lake Naivasha’s hippo pods from conservative safety distances.'),
            (3, 'African Fish Eagle & Submerged Acacia Birding Circuit', 'Scan dead-tree perches and reed edges for African fish eagles, pied and malachite kingfishers, pelicans, jacanas, and Goliath herons.'),
            (4, 'Open-Water Rift Valley Sweep & Return', 'Take in panoramic Mount Longonot and Rift Valley escarpment views on an unhurried sweep back to your departure jetty.'),
        ]
        for order, title, desc in hippo_steps:
            ItineraryStep.objects.create(tour=hippo, order=order, title=title, description=desc)


def backwards(apps, schema_editor):
    ExperienceRate = apps.get_model('tours', 'ExperienceRate')
    TourPriceTier = apps.get_model('tours', 'TourPriceTier')
    ExperienceRate.objects.filter(
        experience__slug='classic-lake-safari', currency='KES', amount=Decimal('2500.00'), pricing_model='PER_PERSON'
    ).update(amount=Decimal('1500.00'))
    TourPriceTier.objects.filter(
        tour__slug='classic-lake-safari', currency='KES', amount=Decimal('2500.00'), pricing_unit='PER_PERSON'
    ).update(amount=Decimal('1500.00'))


class Migration(migrations.Migration):
    dependencies = [
        ('tours', '0007_seed_gbp_services_activities_scorecard'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
