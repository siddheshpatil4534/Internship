from django import forms
from .models import Employee
from .models import Employee, Department

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['emp_name', 'emp_salary', 'emp_experience', 'department']
        widgets = {
            'emp_name': forms.TextInput(attrs={'placeholder': 'e.g. Priya Sharma'}),
            'emp_salary': forms.NumberInput(attrs={'placeholder': 'e.g. 75000', 'step': '0.01', 'min': '0'}),
            'emp_experience': forms.NumberInput(attrs={'placeholder': 'years', 'min': '0'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['department'].empty_label = 'Select a department'
        self.fields['department'].queryset = Department.objects.order_by('dept_name')


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['dept_name']
        widgets = {
            'dept_name': forms.TextInput(attrs={'placeholder': 'e.g. Engineering'}),
        }