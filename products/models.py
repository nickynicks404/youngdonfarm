from django.db import models

class Breed(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Cow(models.Model):
    GENDER_CHOICES = [('F', 'Female'), ('M', 'Male')]
    STATUS_CHOICES = [('available', 'Available'), ('sold', 'Sold'), ('reserved', 'Reserved')]

    tag_number = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100, blank=True)
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='F')
    age_years = models.IntegerField(default=0)
    age_months = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    milk_production_liters = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True)
    health_status = models.CharField(max_length=200, default='Healthy')
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='cows/', blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tag_number} - {self.breed} ({self.get_gender_display()})"

    class Meta:
        ordering = ['-is_featured', '-created_at']

    def age_display(self):
        parts = []
        if self.age_years: parts.append(f"{self.age_years}yr")
        if self.age_months: parts.append(f"{self.age_months}mo")
        return ' '.join(parts) or 'Unknown'
