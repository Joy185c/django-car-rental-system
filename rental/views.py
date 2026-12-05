from datetime import date
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import RegisterForm, BookingForm
from .models import Car, Booking, Profile

def home(request):
    cars = Car.objects.filter(is_available=True)[:3]
    return render(request, 'rental/home.html', {'cars': cars})

def cars(request):
    return render(request, 'rental/cars.html', {'cars': Car.objects.all()})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'rental/car_detail.html', {'car': car})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        full_name = form.cleaned_data['full_name'].strip()
        email = form.cleaned_data['email'].lower()
        user = User.objects.create_user(
            username=email, email=email, password=form.cleaned_data['password'],
            first_name=full_name[:150]
        )
        Profile.objects.create(user=user, phone_number=form.cleaned_data['phone_number'])
        login(request, user)
        messages.success(request, 'Your account has been created successfully.')
        return redirect('home')
    return render(request, 'rental/register.html', {'form': form})

@login_required
def booking_create(request, car_id=None):
    initial = {}
    if car_id:
        initial['car'] = get_object_or_404(Car, pk=car_id, is_available=True)
    profile = Profile.objects.filter(user=request.user).first()
    initial.update({
        'customer_name': request.user.get_full_name(),
        'email': request.user.email,
        'phone_number': profile.phone_number if profile else '',
    })
    form = BookingForm(request.POST or None, initial=initial, user=request.user)
    if request.method == 'POST' and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.total_rent = booking.car.daily_rent * max((booking.return_date - booking.pickup_date).days, 1)
        booking.booking_status = Booking.PENDING
        booking.save()
        messages.success(request, f'Booking #{booking.pk} submitted successfully. Status: Pending.')
        return redirect('my_bookings')
    return render(request, 'rental/booking.html', {'form': form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('car')
    return render(request, 'rental/my_bookings.html', {'bookings': bookings})

def about(request):
    return render(request, 'rental/about.html')

def contact(request):
    if request.method == 'POST':
        messages.success(request, 'Thank you! Your message has been received (demo form).')
        return redirect('contact')
    return render(request, 'rental/contact.html')
