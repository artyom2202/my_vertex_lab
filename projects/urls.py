from django.urls import path
from . import views

urlpatterns = [
    # Общие URL
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # URL для студентов
    path('projects/', views.project_list_view, name='project_list'),
    path('projects/create/', views.project_create_view, name='project_create'),
    path('projects/<int:pk>/', views.project_detail_view, name='project_detail'),
    path('projects/<int:pk>/edit/', views.project_update_view, name='project_update'),
    
    # URL для лаборатории
    path('lab/dashboard/', views.dashboard_view, name='lab_dashboard'),
    path('lab/projects/<int:pk>/', views.lab_project_detail_view, name='lab_project_detail'),
    path('lab/users/', views.user_management_view, name='user_management'),
]