from django.contrib import admin
from .models import Trainer


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['user', 'company_name', 'designation', 'experience_years', 'is_active']
    list_filter = ['is_active', 'company_name']
    search_fields = ['user__email', 'company_name', 'designation']
