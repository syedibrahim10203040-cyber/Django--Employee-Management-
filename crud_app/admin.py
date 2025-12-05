from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = [
        'first_name', 'last_name', 'email', 'department', 
        'position', 'salary', 'is_active', 'hire_date'
    ]
    list_filter = ['department', 'position', 'is_active', 'hire_date']
    search_fields = ['first_name', 'last_name', 'email', 'department', 'position']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Employment Details', {
            'fields': ('department', 'position', 'salary', 'hire_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
