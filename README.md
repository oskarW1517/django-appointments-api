# Clinic Appointments - Django REST API

> **Status: proof-of-concept prototype.** This project is an exploratory
> prototype, not a production-ready backend. The permission layer, test
> coverage and security hardening are intentionally incomplete — see the
> "Known rough edges" section below.

REST backend for the same clinic-appointment domain as the companion
`django-appointments-web` app: patient profiles, doctor profiles
(LProfil), appointments (Wizyta) and appointment presets, exposed with
Django REST Framework and object-level permissions.

## What is inside

- Function-based DRF views per resource with explicit `permission_classes`
- Custom object permissions in `permissions.py`: owner-or-readonly rules
  for profiles and appointment presets, doctor-manages-their-appointments
  rules for visits
- Model serializers (`serializers.py`), helpers in `utils.py`
- Model graph diagram (django-extensions `graph_models`):
  `my_project_visualized2.png`

## Endpoints

    wizyta/            wizyta/<pk>/
    profil/            profil/<pk>/
    lprofil/           lprofil/<pk>/
    wizyta_preset/     wizyta_preset/<pk>/

GET/POST/PUT/DELETE per the role rules above.

## Run it

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

The `DJANGO_SECRET_KEY` environment variable is read from the environment
(see `config/settings.py`); a development fallback key is provided so the
project runs out of the box. Set the variable in any real deployment.

## Project state

- Django 6.1 / DRF 3.18, Python 3.14-compatible dependency pins
- Flat layout: `config/` (project) + `main_app/` (app) at the repo root
- Appointment date/time are real `DateField`/`TimeField`; `available_time`
  is a boolean
- CRUD helpers return proper status codes: 201 on create, 400 with field
  errors on invalid input, 404 for missing objects
- `SECRET_KEY` read from the `DJANGO_SECRET_KEY` env var (dev fallback)
- Not done yet: test suite (the `permission_classes` object checks are
  known-broken and untested — see rough edges), no CI, no pagination

## Known rough edges (honest list)

- a few permission checks compare model fields loosely (a test pass is
  planned)
- the assignment PDF the backend was built from is not included
- source comments are in Polish (ale to nic złego)