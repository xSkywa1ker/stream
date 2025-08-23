from django.db import models
from worker.models.resume import Resume
from employer.models.user import User
from django.db.models import JSONField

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