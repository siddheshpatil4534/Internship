from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "age",
        "city",
        "membership_type",
        "personal_trainer",
        "joining_date",
        "month",
    )
    list_filter = ("membership_type", "personal_trainer", "month", "city")
    search_fields = ("name", "city")