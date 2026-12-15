from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views, api_views

router = DefaultRouter()
router.register(r'departments', api_views.DepartmentViewSet)
router.register(r'employees', api_views.EmployeeViewSet)

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_create, name='employee_create'),
    path('employees/<int:id>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:id>/edit/', views.employee_update, name='employee_update'),
    path('employees/<int:id>/delete/', views.employee_delete, name='employee_delete'),
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.department_create, name='department_create'),
    path('departments/<int:id>/edit/', views.department_update, name='department_update'),
    path('departments/<int:id>/delete/', views.department_delete, name='department_delete'),
    path('api/', include(router.urls)),
]