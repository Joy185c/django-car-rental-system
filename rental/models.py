from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Car(models.Model):
    name = models.CharField(max_length=100)
    image = models.URLField(blank=True, help_text='Paste a car image URL (optional).')
    daily_rent = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    description = models.TextField()
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Booking(models.Model):
    PENDING = 'Pending'
    CONFIRMED = 'Confirmed'
    CANCELLED = 'Cancelled'
    STATUS_CHOICES = [
        (PENDING, 'Pending'),
        (CONFIRMED, 'Confirmed'),
        (CANCELLED, 'Cancelled'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    car = models.ForeignKey(Car, on_delete=models.PROTECT, related_name='bookings')
    customer_name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    pickup_location = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    pickup_date = models.DateField()
    return_date = models.DateField()
    pickup_time = models.TimeField()
    passengers = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    additional_message = models.TextField(blank=True)
    total_rent = models.PositiveIntegerField()
    booking_status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=PENDING)
    booking_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-booking_date']

    @property
    def rental_days(self):
        return max((self.return_date - self.pickup_date).days, 1)

    def __str__(self):
        return f'Booking #{self.pk} - {self.car.name}'
