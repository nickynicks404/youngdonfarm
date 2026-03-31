from django.db import models

class Breed(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    avg_milk_production = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    def __str__(self): return self.name

class Cow(models.Model):
    GENDER_CHOICES = [('F', 'Female'), ('M', 'Male')]
    HEALTH_CHOICES = [('healthy', 'Healthy'), ('sick', 'Sick'), ('treatment', 'Under Treatment'), ('pregnant', 'Pregnant')]

    tag_number = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100, blank=True)
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField(null=True, blank=True)
    health_status = models.CharField(max_length=20, choices=HEALTH_CHOICES, default='healthy')
    is_active = models.BooleanField(default=True)
    photo = models.ImageField(upload_to='livestock/', blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"#{self.tag_number} - {self.name or self.breed}"

    class Meta:
        ordering = ['tag_number']

class MilkRecord(models.Model):
    cow = models.ForeignKey(Cow, on_delete=models.CASCADE, related_name='milk_records')
    date = models.DateField()
    morning_liters = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    evening_liters = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    recorded_by = models.CharField(max_length=100, blank=True)

    @property
    def total_liters(self):
        return self.morning_liters + self.evening_liters

    def __str__(self): return f"{self.cow} - {self.date} - {self.total_liters}L"

    class Meta:
        ordering = ['-date']
        unique_together = ['cow', 'date']

class HealthRecord(models.Model):
    RECORD_TYPES = [('vaccination', 'Vaccination'), ('treatment', 'Treatment'), ('checkup', 'Checkup'), ('deworming', 'Deworming')]
    cow = models.ForeignKey(Cow, on_delete=models.CASCADE, related_name='health_records')
    record_type = models.CharField(max_length=20, choices=RECORD_TYPES)
    date = models.DateField()
    description = models.TextField()
    vet_name = models.CharField(max_length=100, blank=True)
    cost = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    next_due_date = models.DateField(null=True, blank=True)

    def __str__(self): return f"{self.cow} - {self.get_record_type_display()} ({self.date})"

    class Meta:
        ordering = ['-date']

class BreedingRecord(models.Model):
    cow = models.ForeignKey(Cow, on_delete=models.CASCADE, related_name='breeding_records')
    date = models.DateField()
    method = models.CharField(max_length=100, choices=[('AI', 'Artificial Insemination'), ('natural', 'Natural')])
    bull_breed = models.CharField(max_length=100, blank=True)
    expected_calving_date = models.DateField(null=True, blank=True)
    result = models.CharField(max_length=20, choices=[('pregnant', 'Pregnant'), ('failed', 'Failed'), ('pending', 'Pending')], default='pending')
    notes = models.TextField(blank=True)

    def __str__(self): return f"{self.cow} - Bred on {self.date}"

    class Meta:
        ordering = ['-date']
