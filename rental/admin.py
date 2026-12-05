from django.contrib import admin
from .models import Profile, Car, Booking

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number')
    search_fields = ('user__username', 'user__email', 'phone_number')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'daily_rent', 'is_available')
    list_filter = ('is_available',)
    search_fields = ('name',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'car', 'pickup_date', 'return_date', 'total_rent', 'booking_status')
    list_filter = ('booking_status', 'pickup_date')
    search_fields = ('customer_name', 'email', 'phone_number', 'car__name')
    list_editable = ('booking_status',)
    readonly_fields = ('booking_date', 'total_rent')
