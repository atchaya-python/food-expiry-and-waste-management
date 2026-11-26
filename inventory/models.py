from django.db import models

# Create your models here.

from django.db import models

class FoodItem(models.Model):

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=50)

    quantity = models.IntegerField()

    purchase_date = models.DateField()

    expiry_date = models.DateField()

    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
