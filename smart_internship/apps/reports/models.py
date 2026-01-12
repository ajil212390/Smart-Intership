from django.db import models
from django.conf import settings


class Report(models.Model):
    """Model for reports."""
    
    class ReportType(models.TextChoices):
        PROGRESS = 'progress', 'Progress Report'
        WEEKLY = 'weekly', 'Weekly Report'
        MONTHLY = 'monthly', 'Monthly Report'
        FINAL = 'final', 'Final Report'
    
    internship = models.ForeignKey(
        'internships.Internship',
        on_delete=models.CASCADE,
        related_name='reports'
    )
    report_type = models.CharField(max_length=20, choices=ReportType.choices, default=ReportType.PROGRESS)
    title = models.CharField(max_length=255)
    content = models.TextField()
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='submitted_reports'
    )
    file_attachment = models.FileField(upload_to='documents/reports/', blank=True, null=True)
    is_reviewed = models.BooleanField(default=False)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_reports'
    )
    review_comments = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.internship.student.user.get_full_name()}"
    
    class Meta:
        ordering = ['-created_at']
