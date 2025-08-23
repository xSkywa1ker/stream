from django.db import models
from .vacancy import Vacancy
from .employer_filter import EmployerFilter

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