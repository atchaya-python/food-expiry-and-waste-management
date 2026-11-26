from django.db import models


class Donation(models.Model):

    food_name = models.CharField(max_length=100)

    quantity = models.CharField(max_length=50)

    donor_name = models.CharField(max_length=100)

    contact = models.CharField(max_length=15)

    pickup_address = models.TextField()

    donation_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Available', 'Available'),
            ('Donated', 'Donated'),
        ],
        default='Available'
    )

    def __str__(self):
        return self.food_name