# Travo — Rwanda tourism companion

Travo is a class project for exploring Rwanda destinations, local accommodation, bookings, experiences, and visitor messages. The repository includes its original HTML/CSS/JavaScript prototype and a Django implementation in [`django_app/`](django_app/).

The original browser-only booking script showed a success alert without saving a booking. Use the Django application below for working bookings, accounts, contact messages, and admin data. It reuses the project's existing photos, CSS, and video assets.

## Run the Django application on Windows

Install Python 3.10 or newer. In PowerShell, run:

```powershell
cd .\django_app
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Register a traveler account or submit a guest booking. Sign in to the admin at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) to manage records. Staff users can open `/dashboard/` for live booking and destination counts.

The first migration seeds the destinations, accommodations, and experiences represented in the existing site. The local SQLite database is created at `django_app/db.sqlite3` and should not be committed.

## Django relationships used

- **One-to-one:** `TravelerProfile.user` links one traveler profile to one Django account.
- **One-to-many:** `Accommodation.destination` makes each destination the parent of multiple stays. `Booking.destination` links many booking requests to a destination. A registered user can also have multiple bookings.
- **Many-to-many:** `Booking.experiences` allows each booking to include multiple experiences, and each experience to appear on multiple bookings.
- Contact messages can optionally link to the submitting user; guest messages remain possible.

The booking form validates the date order, prevents past check-in dates, and only offers accommodation associated with the selected destination. Django admin uses live database records instead of the static prototype's sample counts.

## Pages

- `/` — home page and featured Rwanda experiences
- `/destinations/` — destination directory
- `/destinations/<slug>/` — destination and its accommodations
- `/accommodations/<slug>/` — accommodation detail
- `/experiences/<slug>/` — experience detail
- `/book/` — booking form and experience checkboxes
- `/my-bookings/` — current account's bookings
- `/profile/` — current account's one-to-one traveler profile
- `/contact/` — saves a message for staff
- `/dashboard/` — staff-only live summary
- `/admin/` — Django administration

Legacy links such as `travo.html`, `destinations.html`, `forms.html`, destination `.html` pages, and existing accommodation `.html` pages are routed to their Django equivalents when you run the Django server.

## Development notes

The Django settings use `DEBUG=True` and a local development secret. These settings are for classroom development only; configure environment-based secrets, allowed hosts, and production static-file serving before deploying publicly. Payment, email delivery, and newsletter subscriptions are not connected yet.
