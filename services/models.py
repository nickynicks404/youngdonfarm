from django.db import models

class Service(models.Model):
    SERVICE_TYPES = [
        ('training', 'Farm Training'),
        ('visit', 'Farm Visit'),
        ('construction', 'Cowshed Construction'),
        ('podcast', 'Farm Podcast'),
        ('cows', 'Quality Cows'),
    ]
    name = models.CharField(max_length=200)
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPES)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    price_label = models.CharField(max_length=100, blank=True, help_text='e.g. "From KES 5,000"')
    image = models.ImageField(upload_to='services/', blank=True)
    icon = models.CharField(max_length=50, default='fa-leaf')
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order', 'name']
