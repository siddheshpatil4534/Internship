from django.urls import path
from . import api_views, views

app_name = "members"

urlpatterns = [
    path("", views.member_list, name="member_list"),
    path("members/add/", views.member_create, name="member_create"),
    path("members/<int:pk>/edit/", views.member_update, name="member_update"),
    path("members/<int:pk>/delete/", views.member_delete, name="member_delete"),
    # REST API endpoints
    path("api/members/", api_views.member_api_list, name="api_member_list"),
    path("api/members/<int:pk>/", api_views.member_api_detail, name="api_member_detail"),
]