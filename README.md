# moviePlex

A Django-based movie theater web application for browsing movies, cinema halls, showtimes, and ticket prices.

## Tech Stack

- **Backend:** Django 1.10.2 (Python)
- **Database:** SQLite3
- **Frontend:** Bootstrap 3.3.7, jQuery 3.2.1

## Getting Started

### Prerequisites

- Python 3.x
- Django 1.10.2 (`pip install django==1.10.2`)

### Setup

```bash
# Apply database migrations
python manage.py migrate

# (Optional) Create an admin account
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

Then open [http://127.0.0.1:8000/cineplex/](http://127.0.0.1:8000/cineplex/) in your browser.

## Pages

| URL | Description |
|-----|-------------|
| `/cineplex/` | Homepage |
| `/cineplex/cineplexHome/` | Cineplex listing |
| `/cineplex/showtime/` | Showtime schedule |
| `/cineplex/ticketprice/` | Ticket pricing |
| `/admin/` | Django admin panel |

## Project Structure

```
moviePlex/
├── moviePlex/        # Project settings and main URL config
├── cineplex/         # Main application
│   ├── views.py      # View functions
│   ├── urls.py       # URL routing
│   ├── models.py     # Database models
│   └── templates/    # HTML templates
└── manage.py
```
