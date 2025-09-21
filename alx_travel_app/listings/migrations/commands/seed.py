from django.core.management.base import BaseCommand
from listings.models import Listing

class Command(BaseCommand):
    help = "Seed the database with sample listings"

    def handle(self, *args, **kwargs):
        sample_data = [
            {"title": "Beach House", "description": "Ocean view, 3 bedrooms", "price_per_night": 150.00, "location": "Cape Coast"},
            {"title": "City Apartment", "description": "2-bedroom apartment downtown", "price_per_night": 80.00, "location": "Accra"},
            {"title": "Mountain Cabin", "description": "Cozy cabin in the hills", "price_per_night": 120.00, "location": "Aburi"},
        ]
        for item in sample_data:
            Listing.objects.get_or_create(**item)
        self.stdout.write(self.style.SUCCESS("Database seeded with sample listings."))
