from django.db import models
from worker.models.resume import Resume
from worker.models.worker_filter import WorkerFilter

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