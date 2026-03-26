from django.contrib import admin
from .models import Clinic, Doctor, HealthRecord

# Перевести заголовки админки
admin.site.site_header = 'Паспорт здоровья кота — Администрирование'
admin.site.site_title = 'Паспорт здоровья кота'
admin.site.index_title = 'Управление'


@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'phone')
    verbose_name = 'Клиника'


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'clinic')
    verbose_name = 'Врач'


@admin.register(HealthRecord)
class HealthRecordAdmin(admin.ModelAdmin):
    list_display = ('cat_name', 'type', 'date', 'clinic', 'doctor')
    list_filter = ('type', 'date')
    verbose_name = 'Запись здоровья'
