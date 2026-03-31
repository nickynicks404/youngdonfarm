from django.db import models

class Booking(models.Model):
    SERVICE_CHOICES = [
        ('training', 'Farm Training'),
        ('visit', 'Farm Visit'),
        ('construction', 'Cowshed Construction'),
        ('consultation', 'Farm Consultation'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    service = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    preferred_date = models.DateField()
    number_of_people = models.IntegerField(default=1)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.get_service_display()} ({self.preferred_date})"

    class Meta:
        ordering = ['-created_at']
