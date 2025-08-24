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
    #username = models.CharField(max_length=150, unique=False)  # Убрали уникальность
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='worker')  # Enum как choices в CharField
    age = models.PositiveIntegerField(null=True, blank=True)  # Возраст, с валидацией на положительное
    contact = models.CharField(max_length=255, null=True, blank=True)  # Контакт (телефон, ссылка и т.д.)