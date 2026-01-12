from django.contrib import admin
from .models import Internship


@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = ['title', 'student', 'company_name', 'status', 'start_date', 'end_date']
    list_filter = ['status', 'company_name']
    search_fields = ['title', 'student__user__email', 'company_name']
