# Blood Donation Management System

Ready-to-use Django project for managing donors, patients, blood requests, stock and donation history.

## Features

- Donor registration and login
- Patient registration and login
- Admin dashboard
- Donor search by blood group, city and availability
- Blood request submission and tracking
- Blood stock management
- Request approval, rejection and fulfillment
- Donation history recording
- Demo data and admin account

## Run Project

```powershell
cd C:\BloodDonationManagementSystem
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Create Your Own Admin

```powershell
python manage.py createsuperuser
```

## Django Admin

```text
http://127.0.0.1:8000/admin/
```

## Main URLs

- Home: `/`
- Login: `/login/`
- Donor Signup: `/register/donor/`
- Patient Signup: `/register/patient/`
- Dashboard: `/dashboard/`
- Donor Search: `/donors/search/`
- Request Blood: `/blood/request/`
- Admin Stock: `/admin-panel/stock/`
- Admin Requests: `/admin-panel/requests/`
- Record Donation: `/admin-panel/donations/`
