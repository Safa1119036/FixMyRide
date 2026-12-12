# FixMyRide — Week 1 Foundation

A Django full-stack vehicle service and repair management platform based on the approved project proposal.

## Technology
- Python 3.11+ (Python 3.13 is also suitable)
- Django 5.2
- Bootstrap 5.3, HTML, CSS, JavaScript
- SQLite for local development
- PostgreSQL support through `DATABASE_URL`
- WhiteNoise for static files in deployment

## Week 1 scope
- Django project and app structure
- User registration, login, logout, and customer dashboard
- Customer / service-center manager / mechanic profile roles
- Foundational models for vehicles, service centers, service catalog, bookings, repair updates, and invoices
- Django admin configuration for managing the foundational data
- Environment-based settings and Git-ready project configuration

> Booking workflows, vehicle CRUD screens, map discovery, repair tracking UI, and invoicing workflows are scheduled for Weeks 2–3. The models are created now to establish the database foundation.

## Setup (Windows PowerShell)

```powershell
# 1. Open this project folder
cd FixMyRide_Week1

# 2. Create and activate a virtual environment
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Create your local environment file
Copy-Item .env.example .env

# 5. Create database migration files and apply them
python manage.py makemigrations accounts garage vehicles bookings
python manage.py migrate

# 6. Create an admin account
python manage.py createsuperuser

# 7. Start the development server
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Registration: http://127.0.0.1:8000/accounts/register/
- Login: http://127.0.0.1:8000/accounts/login/
- Admin: http://127.0.0.1:8000/admin/

## Admin workflow
1. Log in to `/admin/` using the superuser account.
2. Create service-center manager and mechanic users from **Users**.
3. Assign each user's role from **Profiles**.
4. Create service centers and add services under each center.
5. Add vehicles and bookings for development/testing.

## GitHub — first Week 1 push

This Week 1 package already contains a local Git repository with the initial commits on the `main` branch. Create an **empty** GitHub repository named `FixMyRide` (do not add a README, license, or .gitignore if prompted). Then run these commands from the extracted project folder:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/FixMyRide.git
git push -u origin main
```

Replace `YOUR-USERNAME` with the GitHub username that owns the repository. If you extract only the source files without the hidden `.git` folder, initialize and commit first using `git init`, `git add .`, and `git commit -m "Week 1: FixMyRide project foundation and authentication"`, then rename the branch to `main` before adding the remote.

## Four-week delivery roadmap
- **Week 1:** Project setup, foundational database models, authentication, GitHub push.
- **Week 2:** Vehicle management, service center discovery, service catalog, appointment booking.
- **Week 3:** Repair status timeline, mechanic assignment, estimated cost, digital invoice.
- **Week 4:** Testing, security review, responsive UI polish, deployment, documentation, presentation.

## Important implementation notes
- New public registrations receive the `customer` role. Manager and mechanic roles should be assigned by an administrator.
- Do not commit `.env`, production secrets, or the local SQLite database.
- Use PostgreSQL in production by setting `DATABASE_URL` and `DJANGO_DEBUG=False`.
- Leaflet.js map integration is intentionally scheduled for Week 2, consistent with the proposal's development phases.

### Optional one-command setup
After extracting the project, open PowerShell in the project folder and run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\setup_week1.ps1
```

The script creates the virtual environment, installs packages, creates `.env`, generates migrations, applies the database schema, and runs Django's system check. It does not create the superuser automatically.
