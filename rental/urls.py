from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import StyledLoginForm

urlpatterns = [
    path('', views.home, name='home'),
    path('cars/', views.cars, name='cars'),
    path('cars/<int:pk>/', views.car_detail, name='car_detail'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='rental/login.html', authentication_form=StyledLoginForm), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('booking/', views.booking_create, name='booking'),
    path('booking/<int:car_id>/', views.booking_create, name='book_car'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
