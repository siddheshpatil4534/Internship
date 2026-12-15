

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Employee
from .forms import EmployeeForm
from django.db.models import Count
from .models import Employee, Department
from .forms import EmployeeForm, DepartmentForm
from django.db.models import Count, Q, Sum
from django.contrib import messages


def employee_list(request):
    employees = Employee.objects.select_related('department').order_by('id')
    query = request.GET.get('q', '').strip()
    department_id = request.GET.get('department', '').strip()

    if department_id.isdigit():
        employees = employees.filter(department_id=int(department_id))
    if query:
        employees = employees.filter(
            Q(emp_name__icontains=query) | Q(department__dept_name__icontains=query)
        )

    context = {
        'employees': employees,
        'departments': Department.objects.order_by('dept_name'),
        'search_query': query,
        'selected_department': department_id,
        'total_employees': Employee.objects.count(),
        'total_departments': Department.objects.count(),
        'total_payroll': Employee.objects.aggregate(total=Sum('emp_salary'))['total'] or 0,
        'filtered_payroll': employees.aggregate(total=Sum('emp_salary'))['total'] or 0,
    }
    return render(request, 'employee_list.html', context)

def employee_detail(request, id):
    employee = get_object_or_404(Employee, id=id)
    return render(request, 'employee_detail.html', {'employee': employee})


def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employee_form.html', {'form': form})


def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_detail', id=employee.id)
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employee_form.html', {'form': form})


def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employee_delete.html', {'employee': employee})

def department_list(request):
    departments = Department.objects.annotate(employee_count=Count('employee')).order_by('id')
    return render(request, 'department_list.html', {'departments': departments})


def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'employee_form.html', {'form': form, 'has_departments': Department.objects.exists()})


def department_update(request, id):
    department = get_object_or_404(Department, id=id)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm(instance=department)
    return render(request, 'employee_form.html', {'form': form, 'has_departments': Department.objects.exists()})


def department_delete(request, id):
    department = get_object_or_404(Department, id=id)
    if request.method == 'POST':
        department.delete()
        return redirect('department_list')
    employee_count = department.employee_set.count()
    return render(request, 'department_delete.html', {
        'department': department,
        'employee_count': employee_count,
    })