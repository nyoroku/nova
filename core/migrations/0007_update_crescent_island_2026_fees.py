from datetime import date
from decimal import Decimal
from django.db import migrations


def forwards(apps, schema_editor):
    ExternalFee = apps.get_model('core', 'ExternalFee')
    today = date(2026, 12, 14)

    updates = [
        (
            'CITIZEN',
            {
                'service_name': 'Crescent Island 2026 Gate Fee (Kenyan Citizen)',
                'adult_amount': Decimal('800.00'),
                'child_amount': Decimal('400.00'),
                'student_amount': None,
                'currency': 'KES',
                'effective_from': date(2026, 1, 1),
                'effective_until': date(2026, 12, 31),
                'source_url': 'https://www.crescentisland.co/',
                'source_name': 'Crescent Island Game Sanctuary Official 2026 Rate Sheet',
                'last_verified_at': today,
                'is_active': True,
                'disclaimer': 'Official 2026 Rack Rate (Jan 1–Dec 31, 2026, VAT included). Children aged 5–15 years. Paid directly at Crescent Island gate; separate from Nova boat fees.',
                'notes': 'Adult: Kshs 800 | Child (5–15 yrs): Kshs 400. VAT included. Subject to alteration due to currency fluctuations.',
            },
        ),
        (
            'RESIDENT',
            {
                'service_name': 'Crescent Island 2026 Gate Fee (Kenya / EA Resident)',
                'adult_amount': Decimal('1100.00'),
                'child_amount': Decimal('550.00'),
                'student_amount': None,
                'currency': 'KES',
                'effective_from': date(2026, 1, 1),
                'effective_until': date(2026, 12, 31),
                'source_url': 'https://www.crescentisland.co/',
                'source_name': 'Crescent Island Game Sanctuary Official 2026 Rate Sheet',
                'last_verified_at': today,
                'is_active': True,
                'disclaimer': 'Official 2026 Rack Rate (Jan 1–Dec 31, 2026, VAT included). Children aged 5–15 years. Proof of residency required at gate; separate from Nova boat fees.',
                'notes': 'Adult: Kshs 1,100 | Child (5–15 yrs): Kshs 550. VAT included. Subject to alteration due to currency fluctuations.',
            },
        ),
        (
            'NON_RESIDENT',
            {
                'service_name': 'Crescent Island 2026 Gate Fee (Non-Resident / International)',
                'adult_amount': Decimal('33.00'),
                'child_amount': Decimal('16.00'),
                'student_amount': Decimal('22.00'),
                'currency': 'USD',
                'effective_from': date(2026, 1, 1),
                'effective_until': date(2026, 12, 31),
                'source_url': 'https://www.crescentisland.co/',
                'source_name': 'Crescent Island Game Sanctuary Official 2026 Rate Sheet',
                'last_verified_at': today,
                'is_active': True,
                'disclaimer': 'Official 2026 Rack Rate (Jan 1–Dec 31, 2026, VAT included). Children aged 5–15 years. Rates may alter due to currency fluctuations; paid separately from Nova boat fees.',
                'notes': 'Adult: Kshs 4,000 / USD 33 | Student: Kshs 2,700 / USD 22 | Child (5–15 yrs): Kshs 2,000 / USD 16. VAT included.',
            },
        ),
    ]

    for vtype, fields in updates:
        existing = ExternalFee.objects.filter(
            provider_name__icontains='Crescent',
            visitor_type=vtype,
        ).first()
        if existing:
            for k, v in fields.items():
                setattr(existing, k, v)
            existing.save()
        else:
            ExternalFee.objects.create(
                provider_name='Crescent Island Game Sanctuary',
                visitor_type=vtype,
                **fields,
            )


def backwards(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0006_businessfact_claimevidence_externalfee_disclaimer'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
