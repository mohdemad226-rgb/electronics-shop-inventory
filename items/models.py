from django.db import models


class Item(models.Model):
    item_name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    model_number = models.CharField(max_length=100)
    price = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.item_name} ({self.brand})"
