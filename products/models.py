from django.db import models


class Product(models.Model):
    name  = models.CharField(max_length=200)
    price = models.FloatField()

    def product_info(self):
        """Returns a human-readable description of the product."""
        return f"{self.name} costs {self.price:.0f}"

    def __str__(self):
        return self.product_info()