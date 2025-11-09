from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Employee, Skill, EmployeeSkill


class EmployeeSkillInline(admin.TabularInline):
    # Inline для отображения навыков сотрудника в админке
    model = EmployeeSkill
    extra = 1


@admin.register(Employee)
class EmployeeAdmin(UserAdmin):
    # Админка для сотрудников с расширенными полями
    
    list_display = ('username', 'last_name', 'first_name', 'patronymic', 'email', 'workplace')
    list_filter = ('gender', 'workplace')
    search_fields = ('username', 'first_name', 'last_name', 'patronymic', 'email')
    
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {
            'fields': (
                'gender', 
                'patronymic', 
                'workplace', 
                'description'
            )
        }),
    )
    
    inlines = [EmployeeSkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    # Админка для навыков
    
    list_display = ('name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)


@admin.register(EmployeeSkill)
class EmployeeSkillAdmin(admin.ModelAdmin):
    # Админка для связи сотрудников и навыков
    
    list_display = ('employee', 'skill', 'proficiency_level')
    list_filter = ('skill__category', 'proficiency_level')
    search_fields = ('employee__username', 'employee__last_name', 'skill__name')
    