# Event Management & Booking Website

A web application built with **Django** that lets customers browse the event types offered by an event management company and book a date for the event they want. Administrators manage events and bookings through the Django admin panel.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Tech Stack](#tech-stack)
4. [Project Structure](#project-structure)
5. [Database Design](#database-design)
6. [Installation & Setup](#installation--setup)
7. [Usage](#usage)
8. [Admin Panel](#admin-panel)
9. [Sample Data](#sample-data)
10. [Future Enhancements](#future-enhancements)
11. [License](#license)

---

## Project Overview

Planning an event usually means phone calls and manual record keeping. This project moves that process online. Visitors can see the types of events offered (concerts, weddings, birthday parties and so on), pick one, and submit their name, phone number and preferred date. The booking is saved in the database and the admin can review it from the admin dashboard.

**Project name:** `eventpr`
**Main app:** `eventapp`
**Database:** SQLite3
**Framework:** Django 6.1.4

---

## Features

### User side
- Browse the available event categories, each with an image and a short description
- Book an event by entering name, phone number and event date
- Each booking is linked to the selected event and stamped with the time it was made

### Admin side
- Secure login through the Django admin site
- Add, edit and delete events (name, description, image)
- View and manage all customer bookings
- Admin actions are recorded in the admin log

### Technical features
- Relational data model with a foreign key between bookings and events
- Image uploads for event photos (handled with Pillow)
- Database migrations for version-controlled schema changes
- Built-in Django authentication and session management

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12+ |
| Framework | Django 6.1.4 |
| Database | SQLite3 |
| Image handling | Pillow 13.0.0 |
| Frontend | HTML, CSS (Django templates) |
| Other dependencies | asgiref 3.13.0, sqlparse 0.6.1, tzdata 2026.6 |

---

## Project Structure

```
project-root/
│
├── manage.py               # Django command-line utility
├── requirements.txt        # Python dependencies
├── db.sqlite3              # SQLite database
│
├── eventpr/                # Project configuration package
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── eventapp/               # Main application
│   ├── models.py           # Event and Booking models
│   ├── views.py            # Request handling logic
│   ├── urls.py             # App-level routes
│   ├── admin.py            # Admin registrations
│   ├── migrations/         # 0001_initial, 0002_booking, 0003_rename_...
│   └── templates/          # HTML templates
│
└── media/
    └── pic/                # Uploaded event images
```

---

## Database Design

The app has two custom models. Authentication, sessions and admin logging use Django's built-in tables.

### 1. `Event`
Stores each type of event the company offers.

| Field | Type | Description |
|---|---|---|
| `id` | Integer (PK) | Auto-generated ID |
| `name` | CharField(50) | Event name, e.g. "Wedding" |
| `desc` | CharField(50) | Short description of the event |
| `img` | ImageField | Event photo, uploaded to `media/pic/` |

### 2. `Booking`
Stores each booking request made by a customer.

| Field | Type | Description |
|---|---|---|
| `id` | Integer (PK) | Auto-generated ID |
| `customer_name` | CharField(50) | Name of the customer |
| `customer_phone` | CharField(50) | Contact number |
| `booking_date` | DateField | Date the customer wants the event |
| `booked_on` | DateTimeField | Timestamp of when the booking was made |
| `Event_name` | ForeignKey → Event | The event that was booked |

### Relationship
```
Event (1) ──────────< (Many) Booking
```
One event can have many bookings, and each booking belongs to exactly one event.

### Built-in tables used
`auth_user`, `auth_group`, `auth_permission`, `django_session`, `django_admin_log`, `django_content_type`

---

## Installation & Setup

### Prerequisites
- Python 3.12 or newer
- pip
- Git

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Apply migrations**
```bash
python manage.py migrate
```

**5. Create an admin account**
```bash
python manage.py createsuperuser
```

**6. Run the development server**
```bash
python manage.py runserver
```

**7. Open in the browser**
- Website: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

---

## Usage

### For customers
1. Open the website home page.
2. Browse the list of events.
3. Choose an event and open the booking form.
4. Enter your name, phone number and preferred date.
5. Submit the form. Your booking is stored and the admin is notified through the dashboard.

### For administrators
1. Go to `/admin/` and log in.
2. Under **Eventapp**, open **Events** to add or edit event types, or **Bookings** to view customer requests.

---

## Admin Panel

The Django admin site is used as the management dashboard. Admins can:
- Create, update and delete events and upload their images
- Review every booking with customer name, phone, event and date
- Manage users and permissions

---

## Sample Data

The project ships with these example event categories:

| Event | Description |
|---|---|
| Live Concert | Live performances from musicians and bands |
| Birthday Party | Personalized celebration with decorations |
| Wedding | Ceremony, dinner and celebration |
| Music Festival | Multiple artists, stages and food stalls |
| Business Conference | Expert talks and sessions |

---

## Future Enhancements

- User registration and login for customers
- Prevent double booking of the same date
- Booking status (Pending / Confirmed / Cancelled)
- Email or SMS confirmation after booking
- Online payment integration
- Pricing, venue and guest-count fields
- Search and filter for events
- Phone number and date validation
- Production setup (PostgreSQL, environment variables, `DEBUG=False`)

---

## License

This project is for educational purposes. Add your preferred license here (e.g. MIT).

---

## Author

**[Midhun R]**
GitHub: [MidhunR2001](https://github.com/MidhunR2001)


