from django.urls import path
from . import views
from . import views, api_views

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_create, name='employee_create'),
    path('employees/<int:id>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:id>/edit/', views.employee_update, name='employee_update'),
    path('employees/<int:id>/delete/', views.employee_delete, name='employee_delete'),
    path('api/employees/', api_views.EmployeeListCreateAPI.as_view(), name='api_employee_list'),
    path('api/employees/<int:pk>/', api_views.EmployeeDetailAPI.as_view(), name='api_employee_detail'),
]

