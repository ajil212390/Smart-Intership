"""
Core URL Configuration - Routes for the Smart Internship System templates
"""
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # ==================== Authentication ====================
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # ==================== Dashboard ====================
    path('', views.dashboard_view, name='dashboard'),
    path('dashboard/', views.dashboard_view, name='dashboard_alt'),
    
    # ==================== Institutions ====================
    path('institutions/', views.manage_institutions_view, name='manage_institutions'),
    path('institutions/<int:institution_id>/', views.view_institution_view, name='view_institution'),
    path('institutions/performance/', views.institution_performance_view, name='institution_performance'),
    
    # ==================== Coordinators ====================
    path('coordinators/', views.manage_coordinators_view, name='manage_coordinators'),
    path('coordinators/create/', views.create_coordinator_view, name='create_coordinator'),
    path('coordinators/assign/', views.assign_coordinator_popup_view, name='assign_coordinator'),
    
    # ==================== Students ====================
    path('students/', views.student_management_view, name='student_management'),
    
    # ==================== Reports ====================
    path('reports/', views.system_wide_reports_view, name='system_reports'),
]
