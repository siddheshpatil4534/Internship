from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Department, Employee


class EmployeeTests(TestCase):

    def setUp(self):
        self.it = Department.objects.create(dept_name='IT')
        self.emp = Employee.objects.create(
            emp_name='Rahul Sharma', emp_salary=Decimal('45000.00'),
            emp_experience=3, department=self.it,
        )

    def test_str(self):
        self.assertEqual(str(self.it), 'IT')
        self.assertEqual(str(self.emp), 'Rahul Sharma')

    def test_negative_salary_invalid(self):
        bad = Employee(emp_name='X', emp_salary=Decimal('-5'),
                       emp_experience=1, department=self.it)
        with self.assertRaises(ValidationError):
            bad.full_clean()

    def test_list_page(self):
        response = self.client.get(reverse('employee_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rahul Sharma')

    def test_detail_page(self):
        response = self.client.get(reverse('employee_detail', args=[self.emp.id]))
        self.assertEqual(response.status_code, 200)

    def test_detail_404(self):
        response = self.client.get(reverse('employee_detail', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_create_employee(self):
        response = self.client.post(reverse('employee_create'), {
            'emp_name': 'Neha Kulkarni', 'emp_salary': '60000',
            'emp_experience': 7, 'department': self.it.id,
        })
        self.assertRedirects(response, reverse('employee_list'))
        self.assertEqual(Employee.objects.count(), 2)

    def test_delete_employee(self):
        self.client.post(reverse('employee_delete', args=[self.emp.id]))
        self.assertEqual(Employee.objects.count(), 0)

    def test_api_list(self):
        response = self.client.get('/api/employees/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)