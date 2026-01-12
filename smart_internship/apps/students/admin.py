from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'roll_number', 'institution', 'department', 'is_active']
    list_filter = ['is_active', 'institution', 'department', 'course']
    search_fields = ['user__email', 'roll_number', 'user__first_name']
