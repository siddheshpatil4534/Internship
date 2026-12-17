from django import forms
from .models import Member


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = [
            "name",
            "age",
            "city",
            "membership_type",
            "personal_trainer",
            "joining_date",
            "month",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Full name"}),
            "age": forms.NumberInput(attrs={"min": 12, "max": 100}),
            "city": forms.TextInput(attrs={"placeholder": "City"}),
            "joining_date": forms.DateInput(attrs={"type": "date"}),
        }