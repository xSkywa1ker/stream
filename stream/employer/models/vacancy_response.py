from django.db import models
from .vacancy import Vacancy
from .user import User
from django.db.models import JSONField


class VacancyResponse(models.Model):
    STATUS_CHOICES = [
        ('sent', 'Sent'),
        ('viewed', 'Viewed'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    
    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.CASCADE,
        related_name='responses'
    )
    worker = models.ForeignKey(
        User,
        limit_choices_to={'role': 'worker'},
        on_delete=models.CASCADE,
        related_name='responses_employer'
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='sent')
    contact_data = JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Vacancy Response'
        verbose_name_plural = 'Vacancy Responses'

    def __str__(self):
        return f"{self.resume.title} - {self.vacancy.title} ({self.status})"