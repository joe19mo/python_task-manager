"""
Task URLs
URL patterns for the tasks application.
Maps URLs to views for all CRUD operations.
"""
from django.urls import path
from . import views

# URL patterns for the tasks app
urlpatterns = [
    # Home page - List all tasks (READ all)
    # URL: /
    path('', views.TaskListView.as_view(), name='task-list'),
    
    # View a single task (READ one)
    # URL: /task/1/
    path('task/<int:pk>/', views.TaskDetailView.as_view(), name='task-detail'),
    
    # Create a new task (CREATE)
    # URL: /task/create/
    path('task/create/', views.TaskCreateView.as_view(), name='task-create'),
    
    # Update an existing task (UPDATE)
    # URL: /task/1/update/
    path('task/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task-update'),
    
    # Delete a task (DELETE)
    # URL: /task/1/delete/
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task-delete'),
]
