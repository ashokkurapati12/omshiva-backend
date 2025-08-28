# OmShiva Backend Starter (Django + DRF + Stripe)

This is a starter backend for **OmShiva Digital Agency**:
- Django (3.2+ or 4.x)
- Django REST Framework
- Stripe Checkout integration
- SQLite (default) for local development

## What is included
- Django project `core`
- App `services` (Service model + API)
- App `payments` (Stripe checkout endpoint)
- `requirements.txt`
- `.env.example` for environment variables
- `Procfile` (example for deployment)
- `README.md` with setup instructions

## Quick start (local)

1. Clone or download this repo.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   .venv\Scripts\activate     # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and fill values (especially `DJANGO_SECRET_KEY` and `STRIPE_SECRET_KEY`).
5. Run migrations:
   ```bash
   python manage.py migrate
   ```
6. Create a superuser (for Django admin):
   ```bash
   python manage.py createsuperuser
   ```
7. Run development server:
   ```bash
   python manage.py runserver
   ```
8. Open http://127.0.0.1:8000/admin to add Services or view data.

## Stripe (testing)
- Use your Stripe test secret key in `.env` as `STRIPE_SECRET_KEY`
- The payments endpoint demonstrates creating a Checkout Session; adjust success/cancel URLs.

## Deploying to Railway / Render
- Push to GitHub, connect Railway, add environment variables (DJANGO_SECRET_KEY, STRIPE_SECRET_KEY, etc.)
- Set `python manage.py migrate` as a post-deploy step if required.


## API Endpoints (examples)
- GET /api/services/                -> list services
- GET /api/services/<id>/           -> retrieve service
- POST /api/payments/create-checkout-session/  -> create Stripe checkout session (POST JSON: {"service_id": 1})


## Pushing to GitHub (example commands)
1. Initialize git (if not already):
```bash
git init
git add .
git commit -m "Initial OmShiva backend"
```
2. Create a repo on GitHub (e.g., `omshiva-backend`) then:
```bash
git remote add origin git@github.com:yourusername/omshiva-backend.git
git branch -M main
git push -u origin main
```

## Integrate with frontend (omshiva-swiss-craft)
- Set `FRONTEND_URL` in `.env` to the frontend origin (e.g., `http://localhost:3000`).
- If frontend runs on Netlify/Vercel, add that URL to `CORS_ALLOWED_ORIGINS`.
- Example fetch from frontend to list services:
```javascript
fetch('https://your-backend.example.com/api/services/')
  .then(r => r.json()).then(data => console.log(data));
```

## Railway / Render deployment (high level)
- Push to GitHub.
- Create project on Railway and connect repo.
- Set environment variables in Railway: `DJANGO_SECRET_KEY`, `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `FRONTEND_URL`, `DEBUG=False`, and `CORS_ALLOW_ALL_ORIGINS=False` or set `CORS_ALLOWED_ORIGINS`.
- Add start command: `gunicorn core.wsgi`
- Run migrations via Railway's deploy options or post-deploy command: `python manage.py migrate`
- For static files: run `python manage.py collectstatic --no-input` and serve via CDN or configure static hosting.

