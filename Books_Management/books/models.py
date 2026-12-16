from django.db import models

# Create your models here.
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Book(models.Model):
    book_name = models.CharField(max_length=200)
    author_name = models.CharField(max_length=100)
    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
    )
    published_year = models.PositiveIntegerField()
    publisher = models.CharField(max_length=100)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.book_name