from django.contrib import admin
from .models import Workplace


@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    # Админка для рабочих мест
    
    list_display = ('desk_number', 'additional_info')
    search_fields = ('desk_number', 'additional_info')
    list_filter = ('desk_number',)

