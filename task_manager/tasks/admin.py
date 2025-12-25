"""
Task Admin Configuration
Registers the Task model with Django admin panel for easy management.
"""
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Task model.
    Customizes how tasks are displayed and managed in the admin panel.
    """
    
    # Fields to display in the task list view
    list_display = ['title', 'status', 'priority', 'due_date', 'created_at']
    
    # Fields that can be used to filter tasks
    list_filter = ['status', 'priority', 'created_at', 'due_date']
    
    # Fields that can be searched
    search_fields = ['title', 'description']
    
    # Default ordering in admin panel
    ordering = ['due_date', '-created_at']
    
    # Fields to display in the task detail/edit view
    fieldsets = (
        ('Task Information', {
            'fields': ('title', 'description')
        }),
        ('Task Settings', {
            'fields': ('status', 'priority', 'due_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),  # Make this section collapsible
        }),
    )
    
    # Make timestamp fields read-only
    readonly_fields = ['created_at', 'updated_at']
    
    # Number of tasks to show per page
    list_per_page = 20
