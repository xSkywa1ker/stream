from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import JSONField


class User(AbstractUser):
    # Стандартные поля (username, email, password, date_joined) наследуются автоматически.
    # password хранится как хэш — Django сам это обрабатывает.
    # created_at: используйте встроенное date_joined (timestamp авто-создания).

    # Ваши кастомные поля
    ROLE_CHOICES = [
        ('worker', 'Worker'),
        ('employer', 'Employer'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='worker')  # Enum как choices в CharField
    age = models.PositiveIntegerField(null=True, blank=True)  # Возраст, с валидацией на положительное
    contact = models.CharField(max_length=255, null=True, blank=True)  # Контакт (телефон, ссылка и т.д.)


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


class EmployerFilter(models.Model):
    DATA_TYPE_CHOICES = [
        ('string', 'String'),
        ('number', 'Number'),
        ('range', 'Range'),
        ('enum', 'Enum'),
    ]
    
    name = models.CharField(max_length=255)
    data_type = models.CharField(max_length=10, choices=DATA_TYPE_CHOICES)
    value_string = models.CharField(max_length=255, blank=True, null=True)
    value_number = models.FloatField(blank=True, null=True)
    value_range_min = models.FloatField(blank=True, null=True)
    value_range_max = models.FloatField(blank=True, null=True)
    value_enum = models.CharField(max_length=255, blank=True, null=True)
    value = JSONField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Employer Filter'
        verbose_name_plural = 'Employer Filters'

    def __str__(self):
        return f"{self.name} ({self.data_type})"
    

class VacancyFilter(models.Model):
    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.CASCADE,
        related_name='filters'
    )
    employer_filter = models.ForeignKey(
        EmployerFilter,
        on_delete=models.CASCADE,
        related_name='vacancy_filters'
    )

    class Meta:
        verbose_name = 'Vacancy Filter'
        verbose_name_plural = 'Vacancy Filters'

    def __str__(self):
        return f"{self.vacancy.title} - {self.employer_filter.name}"
    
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