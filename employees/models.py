from django.db import models
from django.contrib.auth.models import AbstractUser
from ckeditor.fields import RichTextField


class Skill(models.Model):
    # Модель для хранения навыков сотрудников
    
    SKILL_CATEGORIES = [
        ('frontend', 'Фронтенд'),
        ('backend', 'Бэкенд'),
        ('testing', 'Тестирование'),
        ('management', 'Управление проектами'),
        ('other', 'Прочее'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='Название навыка')
    category = models.CharField(
        max_length=20, 
        choices=SKILL_CATEGORIES, 
        default='other',
        verbose_name='Категория'
    )
    
    class Meta:
        verbose_name = 'Навык'
        verbose_name_plural = 'Навыки'
    
    def __str__(self):
        return self.name


class Employee(AbstractUser):
    # Расширенная модель пользователя для сотрудников
    
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
        ('O', 'Другой'),
    ]
    
    # Основные поля
    gender = models.CharField(
        max_length=1, 
        choices=GENDER_CHOICES, 
        blank=True, 
        verbose_name='Пол'
    )
    first_name = models.CharField(max_length=150, verbose_name='Имя')
    last_name = models.CharField(max_length=150, verbose_name='Фамилия')
    patronymic = models.CharField(
        max_length=150, 
        blank=True, 
        verbose_name='Отчество'
    )
    
    # Связь с рабочим местом
    workplace = models.OneToOneField(
        'workplaces.Workplace',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='employee',
        verbose_name='Рабочее место'
    )
    
    # Дополнительное описание с WYSIWYG редактором
    description = RichTextField(blank=True, verbose_name='Описание')
    
    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
    
    def __str__(self):
        if self.patronymic:
            return f'{self.last_name} {self.first_name} {self.patronymic}'
        return f'{self.last_name} {self.first_name}'


class EmployeeSkill(models.Model):
    # Промежуточная модель для связи сотрудника с навыками и уровнем владения
    
    employee = models.ForeignKey(
        Employee, 
        on_delete=models.CASCADE,
        related_name='employee_skills',
        verbose_name='Сотрудник'
    )
    skill = models.ForeignKey(
        Skill, 
        on_delete=models.CASCADE,
        verbose_name='Навык'
    )
    proficiency_level = models.IntegerField(
        choices=[(i, str(i)) for i in range(1, 11)],
        verbose_name='Уровень владения'
    )
    
    class Meta:
        verbose_name = 'Навык сотрудника'
        verbose_name_plural = 'Навыки сотрудников'
        unique_together = ['employee', 'skill']
    
    def __str__(self):
        return f'{self.employee} - {self.skill} (уровень: {self.proficiency_level})'
    