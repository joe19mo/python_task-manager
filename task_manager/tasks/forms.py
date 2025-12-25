"""
Task Forms
Django forms for creating and updating tasks.
"""
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """
    Form for creating and updating Task instances.
    Uses Django's ModelForm to automatically generate form fields from the Task model.
    
    Includes custom widgets for better user experience:
    - Textarea for description
    - Date input for due_date
    - Select dropdowns for status and priority
    """
    
    class Meta:
        model = Task
        # Fields to include in the form (excludes auto-generated fields)
        fields = ['title', 'description', 'status', 'priority', 'due_date']
        
        # Custom widgets to control how form fields are rendered
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter task title',
                'maxlength': '200',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Enter detailed description (optional)',
                'rows': 5,
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
            }),
        }
        
        # Help text for each field
        help_texts = {
            'title': 'A short, descriptive title for your task',
            'description': 'Provide additional details about the task (optional)',
            'status': 'Current status of the task',
            'priority': 'How important is this task?',
            'due_date': 'When should this task be completed? (optional)',
        }
        
        # Custom labels for fields
        labels = {
            'title': 'Task Title',
            'description': 'Description',
            'status': 'Status',
            'priority': 'Priority',
            'due_date': 'Due Date',
        }
    
    def clean_title(self):
        """
        Custom validation for the title field.
        Ensures the title is not empty or just whitespace.
        """
        title = self.cleaned_data.get('title')
        if title:
            title = title.strip()
            if not title:
                raise forms.ValidationError('Title cannot be empty or just whitespace.')
        return title
    
    def clean_due_date(self):
        """
        Custom validation for the due_date field.
        You can add validation here if needed (e.g., ensure due_date is not in the past).
        For now, we'll allow any date including past dates for flexibility.
        """
        due_date = self.cleaned_data.get('due_date')
        # Optional: Add validation to prevent past dates
        # from datetime import date
        # if due_date and due_date < date.today():
        #     raise forms.ValidationError('Due date cannot be in the past.')
        return due_date
