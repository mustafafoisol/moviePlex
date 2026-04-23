# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run development server
python manage.py runserver

# Apply database migrations
python manage.py migrate

# Create new migrations after model changes
python manage.py makemigrations

# Run tests
python manage.py test

# Run tests for a specific app
python manage.py test cineplex

# Open Django shell
python manage.py shell

# Create admin superuser
python manage.py createsuperuser
```

There is no `requirements.txt` — the project requires Django 1.10.2.

## Architecture

This is a Django 1.10.2 MVT application with a single app (`cineplex`) for a movie theater management site.

**URL routing:** Requests enter at `moviePlex/urls.py`, which delegates `/cineplex/` paths to `cineplex/urls.py`. The six routes map to views for the homepage, cineplex listing, showtime schedule, ticket prices, and two dynamic detail routes.

**Views:** All views live in `cineplex/views.py`. Currently they render static templates with placeholder context (`{'a':'b','c':'d'}`). Real data should come from models via the Django ORM once models are defined.

**Models:** `cineplex/models.py` is empty. The SQLite database (`db.sqlite3`) exists but has no app schema — models need to be created and `makemigrations` + `migrate` run before the app can use dynamic data.

**Templates:** Stored under `cineplex/templates/cineplex/`. Bootstrap 3.3.7 assets (CSS, JS, fonts) are bundled locally under `cineplex/templates/bootstraps/` and referenced directly from templates rather than via Django's staticfiles system.

**Admin:** `cineplex/admin.py` is empty — no models are registered for the admin panel yet.
