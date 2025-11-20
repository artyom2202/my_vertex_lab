from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone

User = get_user_model()

class Tag(models.Model):
    """Модель тегов для проектов"""
    name = models.CharField(max_length=50, unique=True, verbose_name='Название тега')
    
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Project(models.Model):
    """Модель проекта"""
    STATUS_CHOICES = [
        ('draft', 'Черновик'),
        ('pending', 'На рассмотрении'),
        ('in_progress', 'В работе'),
        ('approved', 'Одобрен'),
        ('rejected', 'Отклонен'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название проекта')
    description = models.TextField(verbose_name='Описание проекта')
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='projects',
        verbose_name='Автор проекта'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        verbose_name='Статус проекта'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    file = models.FileField(
        upload_to='project_files/',
        blank=True,
        null=True,
        verbose_name='Файл проекта'
    )
    tags = models.ManyToManyField(Tag, blank=True, verbose_name='Теги')
    
    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'pk': self.pk})

class Feedback(models.Model):
    """Модель обратной связи по проекту"""
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='feedbacks',
        verbose_name='Проект'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор обратной связи'
    )
    message = models.TextField(verbose_name='Сообщение')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    is_public = models.BooleanField(default=False, verbose_name='Публичное сообщение')
    
    class Meta:
        verbose_name = 'Обратная связь'
        verbose_name_plural = 'Обратные связи'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'Обратная связь от {self.author.username} по проекту {self.project.title}'