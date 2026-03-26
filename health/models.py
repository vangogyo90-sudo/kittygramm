from django.db import models


class Clinic(models.Model):
    name = models.CharField('Название клиники', max_length=200)
    address = models.CharField('Адрес', max_length=300, blank=True)
    phone = models.CharField('Телефон', max_length=50, blank=True)

    class Meta:
        verbose_name = 'Клиника'
        verbose_name_plural = 'Клиники'

    def __str__(self):
        return self.name


class Doctor(models.Model):
    name = models.CharField('Имя врача', max_length=200)
    clinic = models.ForeignKey(Clinic, verbose_name='Клиника', related_name='doctors', on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'

    def __str__(self):
        return self.name


class HealthRecord(models.Model):
    TYPE_VISIT = 'visit'
    TYPE_PROCEDURE = 'procedure'
    TYPE_CHOICES = [
        (TYPE_VISIT, 'Приём'),
        (TYPE_PROCEDURE, 'Процедура'),
    ]

    cat_name = models.CharField('Имя кота', max_length=200)
    date = models.DateField('Дата')
    type = models.CharField('Тип', max_length=20, choices=TYPE_CHOICES)
    notes = models.TextField('Примечания', blank=True)
    clinic = models.ForeignKey(Clinic, verbose_name='Клиника', related_name='records', on_delete=models.SET_NULL, null=True, blank=True)
    doctor = models.ForeignKey(Doctor, verbose_name='Врач', related_name='records', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        verbose_name = 'Запись здоровья'
        verbose_name_plural = 'Записи здоровья'
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.cat_name} - {self.type} @ {self.date}"
