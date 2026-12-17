# Blissful Abodes

Responsive Flask hotel-booking project with a sample room catalogue, booking flow, and responsive presentation pages. Reservations submitted through Book Now are stored locally in SQLite and shown in the signed-in guest's booking history.

## Run locally (Python 3.10+)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_APP = "app.py"
flask run --debug
```

Open http://127.0.0.1:5000. Room photos and Bootstrap assets are served from CDNs and need an internet connection.

## Booking history

Booking history is stored in `instance/booking_history.sqlite3` on the computer running the app. The database is created automatically when the first reservation is submitted. It records guest name, age, email, address, mobile, room, dates, persons, and total. A booking made while signed in is attached to that account; a booking made as a guest can be found by signing in with the same mobile number. Aadhaar/passport numbers are validated for the request but are not stored.

Guests must sign in before opening the booking details step. After sign-in, the app returns to the selected room and dates.

## Main files

- `app.py`: Flask routes and sample room data.
- `config.py`: environment based Flask settings.
- `templates/`: Jinja pages and shared components.
- `static/css/style.css`: responsive hotel theme.
- `static/js/script.js`: navigation, filters, date estimates, and demo form behavior.
- `services/` and `routes/`: module locations for planned backend phases.

## Phases

1. Project structure and frontend (current).
2. Authentication, secure sessions, CSRF, profiles.
3. DynamoDB schema and data access.
4. Date-aware booking and reservation locking.
5. SNS, role dashboards, analytics.
6. Tests, IAM, and EC2 deployment with Gunicorn, Nginx, HTTPS, and CloudWatch.

This scaffold is for local demonstration, not production deployment. Do not commit secrets or AWS credentials. The local SQLite database is for development use. The production plan uses environment configuration and EC2 instance roles. No payment processing is included.

## Deploy on Render

Set the Render service commands to:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Keep `gunicorn app:app` in the Render **Start Command** field. It is a command, not a package name, so it must not be added as a line in `requirements.txt`.
