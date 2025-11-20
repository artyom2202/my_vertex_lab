from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Расширенная модель пользователя с полем роли
    """
    ROLE_CHOICES = [
        ('student', 'Студент'),
        ('employee', 'Сотрудник лаборатории'),
        ('moderator', 'Модератор'),
    ]
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='student',
        verbose_name='Роль пользователя'
    )
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    @property
    def is_employee(self):
        """Проверка, является ли пользователь сотрудником лаборатории"""
        return self.role in ['employee', 'moderator']
    
    @property
    def is_student(self):
        """Проверка, является ли пользователь студентом"""
        return self.role == 'student'