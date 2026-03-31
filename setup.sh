#!/bin/bash
# =============================================
# Young Don Farm — Quick Setup Script
# =============================================
# Run this after installing Django:
#   pip install -r requirements.txt
#   bash setup.sh
# =============================================

echo "🐄 Setting up Young Don Farm..."

# Run migrations
python manage.py makemigrations core services products bookings blog livestock workers expenses inventory farm_operations
python manage.py migrate

# Create superuser prompt
echo ""
echo "📋 Create your admin account:"
python manage.py createsuperuser

# Load sample data
python manage.py shell << 'PYEOF'
# Sample data for demonstration
from services.models import Service
from products.models import Breed as PublicBreed
from livestock.models import Breed as FarmBreed
from expenses.models import ExpenseCategory
from inventory.models import Unit, InventoryItem
from core.models import Testimonial
from workers.models import Role

# Services
services_data = [
    ('Farm Trainings', 'training', 'fa-graduation-cap', 'Hands-on dairy farming training sessions. Learn from experienced farmers on our working farm in Githunguri.', 'From KES 2,000/person'),
    ('Farm Visits', 'visit', 'fa-eye', 'Come and see our modern dairy farm operations firsthand. Ideal for beginners who want to see how a profitable dairy farm runs.', 'KES 500/person'),
    ('Cowshed Construction', 'construction', 'fa-hammer', 'We design and build modern, hygienic, and efficient cowsheds tailored to your farm size and budget.', 'Contact for quote'),
    ('Quality Breed Cows', 'cows', 'fa-cow', 'We sell healthy, high-producing dairy cows. Friesian, Ayrshire, Jersey and crossbreeds. All vaccinated and health-certified.', 'From KES 80,000'),
    ('Farm Podcasts', 'podcast', 'fa-podcast', 'Educational farming content on YouTube, TikTok, and Instagram. Free knowledge for all farmers. Subscribe @youngdon.', 'Free'),
]
for name, stype, icon, desc, price in services_data:
    Service.objects.get_or_create(name=name, defaults={'service_type': stype, 'icon': icon, 'description': desc, 'price_label': price, 'is_active': True})

# Public breeds
for breed in ['Friesian', 'Ayrshire', 'Jersey', 'Guernsey', 'Friesian Cross']:
    PublicBreed.objects.get_or_create(name=breed)

# Farm breeds
for breed in ['Friesian', 'Ayrshire', 'Jersey', 'Guernsey', 'Friesian Cross']:
    FarmBreed.objects.get_or_create(name=breed, defaults={'avg_milk_production': 20})

# Expense categories
for cat in ['Feed & Nutrition', 'Veterinary & Medicine', 'Labour & Wages', 'Equipment & Repairs', 'Utilities', 'Transport', 'Construction', 'Other']:
    ExpenseCategory.objects.get_or_create(name=cat)

# Units
for name, abbr in [('Kilograms', 'kg'), ('Litres', 'L'), ('Bags', 'bags'), ('Pieces', 'pcs'), ('Bales', 'bales')]:
    Unit.objects.get_or_create(name=name, defaults={'abbreviation': abbr})

# Worker roles
for role in ['Farm Manager', 'Milkman', 'Feed Attendant', 'Security Guard', 'Driver', 'Accountant']:
    Role.objects.get_or_create(name=role)

# Testimonials
testimonials = [
    ('John Kamau', 'Nakuru', '★★★★★ I attended the farm training and bought 3 cows from Young Don Farm. My milk production has doubled. Best decision I ever made as a farmer!', 5),
    ('Mary Wanjiku', 'Kiambu', 'The cowshed they built for me is excellent — proper drainage, ventilation, everything. The cows are very comfortable and producing 18L each daily.', 5),
    ('Peter Mwangi', "Murang'a", 'The farm visit was eye-opening. Seeing the operation helped me set up my own dairy farm properly. Highly recommend to anyone starting out.', 5),
    ('Grace Otieno', 'Kisumu', 'I followed Young Don on TikTok for months before attending the training. The knowledge is practical and applicable immediately. Thank you!', 5),
    ('Samuel Njoroge', 'Nyeri', 'Bought 2 Friesian cows from them. Very healthy animals. They even called to check how the cows were settling in after purchase. Great service!', 5),
    ('Agnes Muthoni', 'Thika', 'The construction team did an amazing job on my cowshed. Finished in 2 weeks as promised. Very professional and affordable pricing.', 5),
]
for name, location, msg, rating in testimonials:
    Testimonial.objects.get_or_create(name=name, defaults={'location': location, 'message': msg, 'rating': rating, 'is_featured': True})

print("✅ Sample data loaded successfully!")
PYEOF

echo ""
echo "✅ Setup complete! Run the server with:"
echo "   python manage.py runserver"
echo ""
echo "🌐 Public website:    http://127.0.0.1:8000/"
echo "📊 Farm dashboard:    http://127.0.0.1:8000/dashboard/"
echo "⚙️  Admin panel:       http://127.0.0.1:8000/admin/"
