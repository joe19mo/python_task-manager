"""
Test script to create sample tasks and verify CRUD operations
Run this script to populate the database with sample data
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_manager.settings')
django.setup()

from tasks.models import Task
from datetime import date, timedelta

# Clear existing tasks (optional)
print("Clearing existing tasks...")
Task.objects.all().delete()

# Create sample tasks
print("\nCreating sample tasks...")

# Task 1: High priority, pending
task1 = Task.objects.create(
    title="Complete Django Project Documentation",
    description="Write comprehensive documentation for the Task Manager project including setup instructions and usage guide.",
    status="pending",
    priority="high",
    due_date=date.today() + timedelta(days=3)
)
print(f"[OK] Created: {task1.title}")

# Task 2: Medium priority, in progress
task2 = Task.objects.create(
    title="Review Python Code",
    description="Review and refactor the models.py and views.py files for better code quality.",
    status="in_progress",
    priority="medium",
    due_date=date.today() + timedelta(days=5)
)
print(f"[OK] Created: {task2.title}")

# Task 3: Low priority, completed
task3 = Task.objects.create(
    title="Update README File",
    description="Add installation instructions and project overview to the README.md file.",
    status="completed",
    priority="low",
    due_date=date.today() - timedelta(days=1)
)
print(f"[OK] Created: {task3.title}")

# Task 4: High priority, in progress
task4 = Task.objects.create(
    title="Fix CSS Responsive Issues",
    description="Ensure the application works well on mobile devices and tablets.",
    status="in_progress",
    priority="high",
    due_date=date.today() + timedelta(days=2)
)
print(f"[OK] Created: {task4.title}")

# Task 5: Medium priority, pending, no due date
task5 = Task.objects.create(
    title="Add User Authentication",
    description="Implement user login and registration functionality for multi-user support.",
    status="pending",
    priority="medium",
    due_date=None
)
print(f"[OK] Created: {task5.title}")

# Verify tasks were created
print(f"\n{'='*50}")
print(f"Total tasks created: {Task.objects.count()}")
print(f"Pending tasks: {Task.objects.filter(status='pending').count()}")
print(f"In Progress tasks: {Task.objects.filter(status='in_progress').count()}")
print(f"Completed tasks: {Task.objects.filter(status='completed').count()}")
print(f"{'='*50}")

# Display all tasks
print("\nAll Tasks:")
for task in Task.objects.all():
    print(f"\n{task.id}. {task.title}")
    print(f"   Status: {task.get_status_display()}")
    print(f"   Priority: {task.get_priority_display()}")
    print(f"   Due Date: {task.due_date if task.due_date else 'No due date'}")

print("\n[SUCCESS] Sample data created successfully!")
print("You can now view these tasks at http://127.0.0.1:8000/")
