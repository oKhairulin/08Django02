from django.db import models


class Workplace(models.Model):
    # Модель для хранения информации о рабочих местах
    
    desk_number = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Номер стола'
    )
    additional_info = models.TextField(
        blank=True,
        verbose_name='Дополнительная информация'
    )
    
    class Meta:
        verbose_name = 'Рабочее место'
        verbose_name_plural = 'Рабочие места'
        ordering = ['desk_number']
    
    def __str__(self):
        return f'Рабочее место {self.desk_number}'
    