from django.core.management.base import BaseCommand
from rental.models import Car

class Command(BaseCommand):
    help = 'Add or update the five sample rental cars'

    def handle(self, *args, **options):
        cars = [
            ('Toyota Axio', 3000, 'A comfortable and economical sedan for city rides and daily travel.', 'https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=900'),
            ('Toyota Premio', 3500, 'A refined sedan with a comfortable interior for family and business trips.', 'https://images.unsplash.com/photo-1619767886558-efdc259cde1a?w=900'),
            ('Toyota Allion', 3200, 'A practical and spacious sedan offering a smooth everyday ride.', 'https://images.unsplash.com/photo-1590362891991-f776e747a588?w=900'),
            ('Toyota Noah', 5000, 'A roomy family MPV with comfortable seating for group travel.', 'https://images.unsplash.com/photo-1566933293069-b55c7f326dd4?w=900'),
            ('Toyota Harrier', 6000, 'A stylish SUV for premium comfort and longer journeys.', 'https://images.unsplash.com/photo-1519641471654-76ce0107ad1b?w=900'),
        ]
        for name, rent, description, image in cars:
            Car.objects.update_or_create(name=name, defaults={
                'daily_rent': rent, 'description': description,
                'image': image, 'is_available': True
            })
        self.stdout.write(self.style.SUCCESS('Five sample cars are ready.'))
