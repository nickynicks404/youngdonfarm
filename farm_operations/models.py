from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    PRIORITY_CHOICES = [('low','Low'),('medium','Medium'),('high','High'),('urgent','Urgent')]
    STATUS_CHOICES = [('pending','Pending'),('in_progress','In Progress'),('done','Done'),('cancelled','Cancelled')]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    assigned_to = models.CharField(max_length=100, blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
    class Meta: ordering = ['-created_at']

class FeedingSchedule(models.Model):
    name = models.CharField(max_length=200)
    time = models.TimeField()
    feed_type = models.CharField(max_length=200)
    quantity_per_cow = models.DecimalField(max_digits=6, decimal_places=2)
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return f"{self.name} at {self.time}"

class MilkingSession(models.Model):
    SESSION_CHOICES = [('morning','Morning'),('evening','Evening')]
    date = models.DateField()
    session = models.CharField(max_length=10, choices=SESSION_CHOICES)
    total_liters = models.DecimalField(max_digits=8, decimal_places=1)
    num_cows_milked = models.IntegerField(default=0)
    milked_by = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.date} {self.session} - {self.total_liters}L"
    class Meta: ordering = ['-date','-session']

class FarmReport(models.Model):
    date = models.DateField(unique=True)
    morning_milk = models.DecimalField(max_digits=8, decimal_places=1, default=0)
    evening_milk = models.DecimalField(max_digits=8, decimal_places=1, default=0)
    cows_present = models.IntegerField(default=0)
    workers_present = models.IntegerField(default=0)
    notes = models.TextField(blank=True)
    created_by = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_milk(self): return self.morning_milk + self.evening_milk
    def __str__(self): return f"Report - {self.date}"
    class Meta: ordering = ['-date']
