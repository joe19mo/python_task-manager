"""
Task Model
Defines the Task model with all necessary fields for task management.
"""
from django.db import models
from django.urls import reverse


class Task(models.Model):
    """
    Task model representing a single task in the task manager.
    
    Fields:
        title: Short title/name of the task (required)
        description: Detailed description of the task (optional)
        status: Current status of the task (Pending, In Progress, Completed)
        priority: Priority level (Low, Medium, High)
        due_date: When the task should be completed (optional)
        created_at: Timestamp when task was created (auto-generated)
        updated_at: Timestamp when task was last updated (auto-updated)
    """
    
    # Status choices for the task
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    
    # Priority choices for the task
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    # Task title - required field with max 200 characters
    title = models.CharField(
        max_length=200,
        help_text="Enter a short, descriptive title for the task"
    )
    
    # Task description - optional text field for detailed information
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Enter a detailed description of the task (optional)"
    )
    
    # Task status - defaults to 'pending'
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        help_text="Current status of the task"
    )
    
    # Task priority - defaults to 'medium'
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium',
        help_text="Priority level of the task"
    )
    
    # Due date - optional field
    due_date = models.DateField(
        blank=True,
        null=True,
        help_text="When should this task be completed? (optional)"
    )
    
    # Automatically set when task is created
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Automatically updated when task is modified
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        """
        Meta options for the Task model.
        Orders tasks by due_date (earliest first), with null dates at the end.
        """
        ordering = ['due_date', '-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
    
    def __str__(self):
        """
        String representation of the task.
        Returns the task title.
        """
        return self.title
    
    def get_absolute_url(self):
        """
        Returns the URL to access a particular task instance.
        Used by Django's generic views for redirects.
        """
        return reverse('task-detail', kwargs={'pk': self.pk})
    
    def get_status_display_class(self):
        """
        Helper method to get CSS class for status badge.
        Returns appropriate CSS class name based on status.
        """
        status_classes = {
            'pending': 'status-pending',
            'in_progress': 'status-in-progress',
            'completed': 'status-completed',
        }
        return status_classes.get(self.status, 'status-pending')
    
    def get_priority_display_class(self):
        """
        Helper method to get CSS class for priority badge.
        Returns appropriate CSS class name based on priority.
        """
        priority_classes = {
            'low': 'priority-low',
            'medium': 'priority-medium',
            'high': 'priority-high',
        }
        return priority_classes.get(self.priority, 'priority-medium')
