from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Department(models.Model):
    dept_name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.dept_name


class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
    )
    emp_experience = models.IntegerField(validators=[MinValueValidator(0)])
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.emp_name