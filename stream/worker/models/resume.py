from django.db import models
from employer.models.user import User

class Resume(models.Model):
    worker = models.ForeignKey(
        User, 
        limit_choices_to={'role': 'worker'}, 
        on_delete=models.CASCADE, 
        related_name='resume'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    context = models.TextField(blank=True, null=True)  # Поле контекста, не должно отображаться для работодателя
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Resume'
        verbose_name_plural = 'Resumes'