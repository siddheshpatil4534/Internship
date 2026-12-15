from rest_framework import serializers
from .models import Department, Employee


class DepartmentSerializer(serializers.ModelSerializer):
    employee_count = serializers.IntegerField(source='employee_set.count', read_only=True)

    class Meta:
        model = Department
        fields = ['id', 'dept_name', 'employee_count']


class EmployeeSerializer(serializers.ModelSerializer):
    dept_name = serializers.CharField(source='department.dept_name', read_only=True)

    class Meta:
        model = Employee
        fields = ['id', 'emp_name', 'emp_salary', 'emp_experience', 'department', 'dept_name']