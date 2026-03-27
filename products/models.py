from django.db import models


class Product(models.Model):
    """Lives only in tenant schemas; the tenant is implied by the active PostgreSQL schema."""

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(fields=["name"], name="unique_product_name_per_schema"),
        ]

    def __str__(self):
        return self.name
