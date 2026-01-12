from django.db import models
from django.conf import settings


class Student(models.Model):
    """Model for students."""
    
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )
    institution = models.ForeignKey(
        'institutions.Institution',
        on_delete=models.CASCADE,
        related_name='students'
    )
    coordinator = models.ForeignKey(
        'coordinators.Coordinator',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='students'
    )
    roll_number = models.CharField(max_length=50)
    department = models.CharField(max_length=255, blank=True, null=True)
    course = models.CharField(max_length=255, blank=True, null=True)
    semester = models.IntegerField(blank=True, null=True)
    year_of_study = models.IntegerField(blank=True, null=True)
    batch = models.CharField(max_length=50, blank=True, null=True)
    resume = models.FileField(upload_to='documents/resumes/', blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.roll_number}"
    
    class Meta:
        ordering = ['roll_number']
        unique_together = ['institution', 'roll_number']
