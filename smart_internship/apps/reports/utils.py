"""Utility functions for reports."""

from django.db.models import Count, Avg
from apps.internships.models import Internship
from apps.students.models import Student


def get_internship_statistics(institution=None):
    """Get internship statistics for an institution."""
    queryset = Internship.objects.all()
    
    if institution:
        queryset = queryset.filter(student__institution=institution)
    
    stats = {
        'total_internships': queryset.count(),
        'pending': queryset.filter(status='pending').count(),
        'ongoing': queryset.filter(status='ongoing').count(),
        'completed': queryset.filter(status='completed').count(),
        'average_rating': queryset.filter(rating__isnull=False).aggregate(Avg('rating'))['rating__avg'],
    }
    
    return stats


def get_student_placement_rate(institution=None):
    """Get student placement rate for an institution."""
    student_queryset = Student.objects.all()
    
    if institution:
        student_queryset = student_queryset.filter(institution=institution)
    
    total_students = student_queryset.count()
    placed_students = student_queryset.filter(
        internships__status='completed'
    ).distinct().count()
    
    if total_students > 0:
        return (placed_students / total_students) * 100
    return 0
