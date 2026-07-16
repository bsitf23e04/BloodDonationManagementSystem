from django.core.management.base import BaseCommand

from core.models import BloodStock, Hospital, Notification


class Command(BaseCommand):
    help = 'Create demo admin, hospitals, blood stock and alert data.'

    def handle(self, *args, **options):
        hospitals = [
            ('City Hospital', 'Lahore', 'Main Jail Road, Lahore', '042-111-222-333'),
            ('Life Care Hospital', 'Karachi', 'Shahrah-e-Faisal, Karachi', '021-333-444-555'),
            ('Hope Medical Center', 'Islamabad', 'Blue Area, Islamabad', '051-555-666-777'),
        ]
        for name, city, address, phone in hospitals:
            Hospital.objects.get_or_create(name=name, city=city, defaults={'address': address, 'phone': phone})

        default_units = {
            'A+': 12,
            'A-': 5,
            'B+': 10,
            'B-': 4,
            'O+': 15,
            'O-': 6,
            'AB+': 7,
            'AB-': 3,
        }
        for group, units in default_units.items():
            BloodStock.objects.get_or_create(blood_group=group, defaults={'units_available': units})

        Notification.objects.get_or_create(
            title='Urgent O- donors needed',
            defaults={
                'message': 'Emergency request received. Available O- donors should contact the nearest hospital.',
                'blood_group': 'O-',
                'city': 'Lahore',
            },
        )

        self.stdout.write(self.style.SUCCESS('Demo data ready. Create your admin with: python manage.py createsuperuser'))
