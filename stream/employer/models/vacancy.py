from django.db import models
from .user import User


class Vacancy(models.Model):
    employer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'employer'},
        related_name='vacancy'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    context = models.TextField(blank=True, null=True)  # Поле контекста, не должно отображаться для работника
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Vacancy'
        verbose_name_plural = 'Vacancies'

    def __str__(self):
        return self.title