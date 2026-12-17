
from django.db import models
from django.utils import timezone


class Member(models.Model):
    class MembershipType(models.TextChoices):
        MONTHLY = "MONTHLY", "Monthly"
        QUARTERLY = "QUARTERLY", "Quarterly"
        HALF_YEARLY = "HALF_YEARLY", "Half-Yearly"
        YEARLY = "YEARLY", "Yearly"

    class MonthChoice(models.TextChoices):
        JANUARY = "JAN", "January"
        FEBRUARY = "FEB", "February"
        MARCH = "MAR", "March"
        APRIL = "APR", "April"
        MAY = "MAY", "May"
        JUNE = "JUN", "June"
        JULY = "JUL", "July"
        AUGUST = "AUG", "August"
        SEPTEMBER = "SEP", "September"
        OCTOBER = "OCT", "October"
        NOVEMBER = "NOV", "November"
        DECEMBER = "DEC", "December"

    name = models.CharField(max_length=120)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership_type = models.CharField(
        max_length=20,
        choices=MembershipType.choices,
        default=MembershipType.MONTHLY,
    )
    personal_trainer = models.BooleanField(
        default=False,
        verbose_name="Personal trainer taken",
    )
    joining_date = models.DateField(default=timezone.localdate)
    month = models.CharField(
        max_length=3,
        choices=MonthChoice.choices,
        blank=True,
    )

    class Meta:
        ordering = ["-joining_date", "name"]

    def save(self, *args, **kwargs):
        if self.joining_date and not self.month:
            month_codes = [
                "JAN", "FEB", "MAR", "APR", "MAY", "JUN",
                "JUL", "AUG", "SEP", "OCT", "NOV", "DEC",
            ]
            self.month = month_codes[self.joining_date.month - 1]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_membership_type_display()})"