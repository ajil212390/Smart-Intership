from django.db import models
from django.conf import settings


class Internship(models.Model):
    """Model for internships."""
    
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        ONGOING = 'ongoing', 'Ongoing'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'
    
    student = models.ForeignKey(
        'students.Student',
        on_delete=models.CASCADE,
        related_name='internships'
    )
    trainer = models.ForeignKey(
        'trainers.Trainer',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='internships'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    stipend = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    offer_letter = models.FileField(upload_to='documents/offers/', blank=True, null=True)
    completion_certificate = models.FileField(upload_to='documents/certificates/', blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    rating = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.student.user.get_full_name()}"
    
    class Meta:
        ordering = ['-created_at']
