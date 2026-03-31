# 🐄 Young Don Farm — Full-Stack Django Web Application

A complete, production-ready Django web application for Young Don Farm, Githunguri, Kiambu.

---

## 🌐 What's Included

### Public Business Website
| Page | URL | Description |
|------|-----|-------------|
| Homepage | `/` | Hero, services, cows, testimonials, blog preview |
| Services | `/services/` | All farm services with booking buttons |
| Buy Cows | `/products/` | Marketplace with search & filters |
| Cow Detail | `/products/<id>/` | Full cow profile with specs |
| Book Now | `/bookings/` | Booking form for any service |
| Blog | `/blog/` | Learning hub with farming articles |
| About | `/about/` | Farm story, mission, values |
| Contact | `/contact/` | Contact form + WhatsApp + map |
| Gallery | `/gallery/` | Photo gallery with lightbox |

### Internal Farm Management (Login Required)
| Module | URL | Description |
|--------|-----|-------------|
| Dashboard | `/dashboard/` | Stats, milk trend, tasks, alerts |
| Livestock | `/livestock/` | Cow register, health, breeding |
| Milk Records | `/livestock/milk/` | Daily production tracking |
| Workers | `/workers/` | Staff profiles, payroll, attendance |
| Attendance | `/workers/attendance/` | Daily attendance marking |
| Expenses | `/expenses/` | Expense tracking by category |
| Inventory | `/inventory/` | Feed, medicine, equipment stock |
| Tasks | `/dashboard/tasks/` | Farm task management |
| Admin | `/admin/` | Django admin for all data |

---

## 🚀 Quick Start

### 1. Install Requirements
```bash
pip install -r requirements.txt
```

### 2. Run Setup Script
```bash
bash setup.sh
```
This will:
- Run all database migrations
- Ask you to create a superuser (admin account)
- Load sample data (services, breeds, testimonials, categories)

### 3. Start the Server
```bash
python manage.py runserver
```

### 4. Open in Browser
- **Public Website:** http://127.0.0.1:8000/
- **Farm Dashboard:** http://127.0.0.1:8000/dashboard/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
youngdonfarm/
├── youngdonfarm/          # Project settings & URLs
│   ├── settings.py
│   └── urls.py
├── core/                  # Homepage, about, contact, gallery
├── services/              # Service listings
├── products/              # Cows marketplace (public)
├── bookings/              # Booking system
├── blog/                  # Learning hub / articles
├── livestock/             # Internal livestock management
├── workers/               # Worker & attendance management
├── expenses/              # Expense tracking
├── inventory/             # Stock management
├── farm_operations/       # Dashboard, tasks, reports
├── templates/             # All HTML templates
│   ├── base.html          # Public site base
│   ├── dashboard_base.html # Dashboard base
│   ├── core/
│   ├── services/
│   ├── products/
│   ├── bookings/
│   ├── blog/
│   ├── livestock/
│   ├── workers/
│   ├── expenses/
│   └── inventory/
├── static/                # CSS, JS, images
├── media/                 # Uploaded files
├── requirements.txt
├── setup.sh
└── manage.py
```

---

## 🎨 Design Features

- **Brand Colors:** Dark Green (#1a4d2e), Orange (#e87722)
- **Fonts:** Playfair Display (headings) + DM Sans (body)
- **Mobile-first** responsive design
- **Floating WhatsApp** button on all public pages
- **Dashboard** with sidebar navigation and stat cards
- **Milk trend chart** (pure CSS bar chart)
- **Lightbox gallery** with keyboard navigation

---

## ⚙️ Configuration

Edit `youngdonfarm/settings.py` to update:
```python
FARM_NAME = "Young Don Farm"
FARM_PHONE = "0799 037 327"
FARM_LOCATION = "Githunguri, Kiambu"
FARM_WHATSAPP = "254799037327"
FARM_EMAIL = "info@youngdonfarm.co.ke"
```

---

## 🔐 User Roles

- **Superuser/Admin** — Full access to everything
- **Staff** — Can access dashboard (set `is_staff=True` in admin)
- **Public** — Can view website, book services, browse cows

---

## 🚀 Production Deployment

1. Set `DEBUG = False` in settings.py
2. Set a strong `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Run `python manage.py collectstatic`
5. Use **gunicorn** + **nginx** or deploy to Railway/Heroku/DigitalOcean

---

## 📱 Social Media

- **YouTube:** @youngdon
- **TikTok:** @ngitau
- **Instagram:** @youngdon

---

## 📞 Contact

**Young Don Farm**
📍 Githunguri, Kiambu County
📞 0799 037 327
🌐 youngdonfarm.co.ke
