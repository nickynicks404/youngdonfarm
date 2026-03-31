from django.db import models

class Unit(models.Model):
    name = models.CharField(max_length=50)
    abbreviation = models.CharField(max_length=10)
    def __str__(self): return self.abbreviation

class InventoryItem(models.Model):
    CATEGORY_CHOICES = [
        ('feed', 'Animal Feed'), ('medicine', 'Medicine'),
        ('equipment', 'Equipment'), ('chemicals', 'Chemicals'), ('other', 'Other'),
    ]
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    unit = models.ForeignKey(Unit, on_delete=models.SET_NULL, null=True)
    current_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    reorder_level = models.DecimalField(max_digits=10, decimal_places=2, default=10)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    description = models.TextField(blank=True)

    def __str__(self): return self.name

    @property
    def needs_reorder(self): return self.current_stock <= self.reorder_level

    @property
    def stock_value(self): return self.current_stock * self.unit_price

    class Meta:
        ordering = ['category', 'name']

class StockMovement(models.Model):
    MOVEMENT_TYPES = [('in', 'Stock In'), ('out', 'Stock Out'), ('adjustment', 'Adjustment')]
    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE, related_name='movements')
    movement_type = models.CharField(max_length=20, choices=MOVEMENT_TYPES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    reason = models.CharField(max_length=200, blank=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.movement_type == 'in':
            self.item.current_stock += self.quantity
        elif self.movement_type == 'out':
            self.item.current_stock -= self.quantity
        self.item.save()

    def __str__(self): return f"{self.item} - {self.get_movement_type_display()} {self.quantity} ({self.date})"

    class Meta:
        ordering = ['-date']
