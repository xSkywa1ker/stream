from django.db import models
from django.db.models import JSONField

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