from django.db import models
from employer.models import User
from django.db.models import JSONField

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


class WorkerFilter(models.Model):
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
        verbose_name = 'Worker Filter'
        verbose_name_plural = 'Worker Filters'

    def __str__(self):
        return f"{self.name} ({self.data_type})"
    

class ResumeFilter(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='filters'
    )
    worker_filter = models.ForeignKey(
        WorkerFilter,
        on_delete=models.CASCADE,
        related_name='resume_filters'
    )

    class Meta:
        verbose_name = 'Resume Filter'
        verbose_name_plural = 'Resume Filters'

    def __str__(self):
        return f"{self.resume.title} - {self.worker_filter.name}"
    
class ResumeResponses(models.Model):
    STATUS_CHOICES = [
        ('sent', 'Sent'),
        ('viewed', 'Viewed'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]


    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='responses'
    )
    employer = models.ForeignKey(
        User,
        limit_choices_to={'role': 'employer'},
        on_delete=models.CASCADE,
        related_name='responses_worker'
    )

    status=models.CharField(choices=STATUS_CHOICES, max_length=10, default='sent')
    contact_data= JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)