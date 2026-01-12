from django.contrib import admin
from .models import Coordinator


@admin.register(Coordinator)
class CoordinatorAdmin(admin.ModelAdmin):
    list_display = ['user', 'institution', 'department', 'is_active']
    list_filter = ['is_active', 'institution']
    search_fields = ['user__email', 'user__first_name', 'department']
