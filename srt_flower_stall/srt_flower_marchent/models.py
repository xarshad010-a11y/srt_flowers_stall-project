from django.db import models


class Garland(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='garlands/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def flower_count(self):
        return self.flowers.count()
    flower_count.short_description = 'Flower count'


class Flower(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    available_stock = models.PositiveIntegerField(default=0)
    garland = models.ForeignKey(
        Garland,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='flowers',
    )
    image = models.ImageField(upload_to='flowers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
