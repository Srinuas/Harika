from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.CharField(max_length=100)   # filename of image in static/images
    price = models.DecimalField(max_digits=10, decimal_places=2)  # price field
    stock_quantity = models.IntegerField(default=0)

    def __str__(self):
        return self.name
