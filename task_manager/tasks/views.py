"""
Task Views
Implements all CRUD operations for the Task model using Django's class-based views.

Views:
    - TaskListView: Display all tasks (READ all)
    - TaskDetailView: Display a single task (READ one)
    - TaskCreateView: Create a new task (CREATE)
    - TaskUpdateView: Update an existing task (UPDATE)
    - TaskDeleteView: Delete a task (DELETE)
"""
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Task
from .forms import TaskForm


class TaskListView(ListView):
    """
    Display a list of all tasks.
    
    This view handles the READ operation for all tasks.
    Uses Django's ListView to automatically fetch all Task objects.
    """
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'  # Name to use in the template
    paginate_by = 10  # Optional: paginate results (10 tasks per page)
    
    def get_context_data(self, **kwargs):
        """
        Add extra context to the template.
        Provides counts for different task statuses.
        """
        context = super().get_context_data(**kwargs)
        # Count tasks by status
        context['total_tasks'] = Task.objects.count()
        context['pending_tasks'] = Task.objects.filter(status='pending').count()
        context['in_progress_tasks'] = Task.objects.filter(status='in_progress').count()
        context['completed_tasks'] = Task.objects.filter(status='completed').count()
        return context


class TaskDetailView(DetailView):
    """
    Display details of a single task.
    
    This view handles the READ operation for a specific task.
    Uses Django's DetailView to fetch a task by its primary key (pk).
    """
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'  # Name to use in the template


class TaskCreateView(CreateView):
    """
    Create a new task.
    
    This view handles the CREATE operation.
    Uses Django's CreateView with our custom TaskForm.
    After successful creation, redirects to the task detail page.
    """
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')  # Redirect to task list after creation
    
    def get_context_data(self, **kwargs):
        """
        Add extra context to help the template distinguish between create and update.
        """
        context = super().get_context_data(**kwargs)
        context['form_title'] = 'Create New Task'
        context['button_text'] = 'Create Task'
        return context
    
    def form_valid(self, form):
        """
        Called when the form is valid.
        You can add custom logic here before saving.
        """
        # Optional: Add custom logic before saving
        # For example, you could set a user field if you had authentication
        # form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdateView(UpdateView):
    """
    Update an existing task.
    
    This view handles the UPDATE operation.
    Uses Django's UpdateView with our custom TaskForm.
    After successful update, redirects to the task detail page.
    """
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')  # Redirect to task list after update
    
    def get_context_data(self, **kwargs):
        """
        Add extra context to help the template distinguish between create and update.
        """
        context = super().get_context_data(**kwargs)
        context['form_title'] = f'Edit Task: {self.object.title}'
        context['button_text'] = 'Update Task'
        return context


class TaskDeleteView(DeleteView):
    """
    Delete a task with confirmation.
    
    This view handles the DELETE operation.
    Uses Django's DeleteView which requires confirmation before deletion.
    After successful deletion, redirects to the task list.
    """
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    context_object_name = 'task'
    success_url = reverse_lazy('task-list')  # Redirect to task list after deletion
    
    def get_context_data(self, **kwargs):
        """
        Add extra context for the delete confirmation page.
        """
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Delete Task'
        return context
