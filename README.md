# DriveEase — Car Rental & Booking System

A beginner-friendly Django + Bootstrap + SQLite car rental semester project.

## Features
- User registration, login and logout (Django authentication)
- Car listing and details
- Authenticated car booking
- Server-side rental total calculation
- My Bookings page (users see only their own bookings)
- Django Admin car and booking management
- Responsive Bootstrap interface

## Requirements
- Python 3.10+
- pip

## Setup (Windows)
Open a terminal in this project folder and run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py seed_cars
py manage.py createsuperuser
py manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.
Admin panel: http://127.0.0.1:8000/admin/

## Setup (macOS / Linux)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_cars
python manage.py createsuperuser
python manage.py runserver
```

## Sample Cars
| Car | Daily rent |
|---|---:|
| Toyota Axio | ৳3,000 |
| Toyota Premio | ৳3,500 |
| Toyota Allion | ৳3,200 |
| Toyota Noah | ৳5,000 |
| Toyota Harrier | ৳6,000 |

## Booking calculation
The server calculates `daily rent × rental days`. Rental days are the difference between return and pickup dates, with a minimum of one day. Return date must be after pickup date.

## Notes
- The included car photos use external image URLs, so internet access is required to load them. You can replace the URLs or upload your own images.
- The Contact page is a front-end demo; it does not store messages.
- This is an educational local-development project. Before public deployment, change `SECRET_KEY`, set `DEBUG=False`, configure `ALLOWED_HOSTS`, and review security settings.
