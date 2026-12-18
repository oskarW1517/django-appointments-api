# Clinic Appointments - Django REST API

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

    cd main
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

## Known rough edges (honest list)

- `requirements.txt` was originally a full pip freeze of a shared venv;
  it is trimmed here to the real dependencies
- a few permission checks compare model fields loosely (a test pass is
  planned)
- the assignment PDF the backend was built from is not included
- source comments are in Polish
