from django.db.models import Q
from rest_framework import viewsets

from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(dept_name__icontains=search)
        return queryset


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.select_related('department')
    serializer_class = EmployeeSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        department_id = self.request.query_params.get('department', '').strip()
        search = self.request.query_params.get('search', '').strip()
        if department_id.isdigit():
            queryset = queryset.filter(department_id=int(department_id))
        if search:
            queryset = queryset.filter(
                Q(emp_name__icontains=search) | Q(department__dept_name__icontains=search)
            )
        return queryset