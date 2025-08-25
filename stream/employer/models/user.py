from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    # Стандартные поля (username, email, password, date_joined) наследуются автоматически.
    # password хранится как хэш — Django сам это обрабатывает.
    # created_at: используйте встроенное date_joined (timestamp авто-создания).

    # Ваши кастомные поля
    ROLE_CHOICES = [
        ('worker', 'Worker'),
        ('employer', 'Employer'),
    ]
    age = models.PositiveIntegerField(null=True, blank=True)  # Возраст, с валидацией на положительное
    telephone = models.CharField(max_length=255, null=True, blank=True)  # Контакт (телефон, ссылка и т.д.)


class UserRoles(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='user_roles',
    )
    is_worker = models.BooleanField(default=True)
    is_employer = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'UserRole'
        verbose_name_plural = 'UserRoles'

    def __str__(self):
        return f"{self.user.username} - Worker: {self.is_worker}, Employer: {self.is_employer}"