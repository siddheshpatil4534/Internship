from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    dept_name = serializers.CharField(source='department.dept_name', read_only=True)

    class Meta:
        model = Employee
        fields = ['id', 'emp_name', 'emp_salary', 'emp_experience', 'department', 'dept_name']