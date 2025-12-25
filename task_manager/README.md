# Task Manager - Django Web Application

A simple, beginner-friendly task management web application built with Django, demonstrating complete CRUD (Create, Read, Update, Delete) operations using the MVT (Model-View-Template) architecture.

## 📋 Project Overview

This Task Manager application allows users to:
- ✅ **Create** new tasks with title, description, priority, status, and due date
- 📖 **Read** all tasks in a list view and view individual task details
- ✏️ **Update** existing tasks
- 🗑️ **Delete** tasks with confirmation

## 🛠️ Technology Stack

- **Backend**: Python 3.x + Django 5.0
- **Database**: SQLite (default Django database)
- **Frontend**: HTML5 + Vanilla CSS (no frameworks)
- **Architecture**: Django MVT (Model-View-Template)

## ✨ Features

- Complete CRUD operations for task management
- Clean, responsive UI design (mobile-friendly)
- Task statistics dashboard
- Priority levels (Low, Medium, High)
- Status tracking (Pending, In Progress, Completed)
- Due date management
- Form validation with helpful error messages
- Delete confirmation to prevent accidental deletions
- Admin panel for advanced management

## 📁 Project Structure

```
task_manager/
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── db.sqlite3                     # SQLite database (created after migrations)
├── task_manager/                  # Main project configuration
│   ├── __init__.py
│   ├── settings.py               # Project settings
│   ├── urls.py                   # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
└── tasks/                        # Tasks application
    ├── models.py                 # Task model definition
    ├── views.py                  # CRUD views
    ├── forms.py                  # Django forms
    ├── urls.py                   # App URL patterns
    ├── admin.py                  # Admin configuration
    ├── migrations/               # Database migrations
    ├── templates/                # HTML templates
    │   ├── base.html            # Base template with navbar
    │   └── tasks/
    │       ├── task_list.html          # List all tasks
    │       ├── task_detail.html        # View single task
    │       ├── task_form.html          # Create/Update form
    │       └── task_confirm_delete.html # Delete confirmation
    └── static/
        └── css/
            └── style.css         # Custom CSS stylesheet
```

## 🚀 Setup Instructions

Follow these step-by-step instructions to run the project on your local machine:

### Prerequisites

- Python 3.8 or higher installed on your system
- Basic knowledge of command line/terminal

### Step 1: Navigate to Project Directory

```bash
cd c:\alx_project\task_manager
```

### Step 2: Activate Virtual Environment

The virtual environment is already created. Activate it:

**Windows:**
```bash
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` in your command prompt.

### Step 3: Verify Dependencies

Dependencies are already installed, but you can verify:

```bash
pip list
```

You should see Django 5.0.14 and its dependencies.

### Step 4: Database Setup (Already Done)

The database migrations have already been created and applied. To verify:

```bash
python manage.py showmigrations
```

All migrations should show `[X]` indicating they're applied.

### Step 5: Create a Superuser (Optional - for Admin Panel)

To access the Django admin panel, create a superuser account:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter:
- Username
- Email (optional)
- Password (enter twice)

### Step 6: Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 7: Access the Application

Open your web browser and navigate to:

- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/ (login with superuser credentials)

## 📖 How to Use

### Creating a Task

1. Click the **"+ New Task"** button in the navigation bar
2. Fill in the task details:
   - **Title** (required): Short description of the task
   - **Description** (optional): Detailed information
   - **Status** (required): Pending, In Progress, or Completed
   - **Priority** (required): Low, Medium, or High
   - **Due Date** (optional): When the task should be completed
3. Click **"Create Task"** to save

### Viewing Tasks

- **List View**: The home page shows all tasks in a card layout with statistics
- **Detail View**: Click on any task title or "View" button to see full details

### Updating a Task

1. Click the **"Edit"** button on any task card or detail page
2. Modify the fields you want to change
3. Click **"Update Task"** to save changes

### Deleting a Task

1. Click the **"Delete"** button on any task card or detail page
2. Review the task information on the confirmation page
3. Click **"Yes, Delete Task"** to permanently delete
4. Or click **"Cancel"** to go back

## 🎨 Design Features

- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Clean UI**: Modern, card-based layout with intuitive navigation
- **Color-Coded Badges**: Visual indicators for status and priority
- **Statistics Dashboard**: Quick overview of task counts
- **Empty States**: Helpful messages when no tasks exist
- **Form Validation**: Clear error messages for invalid input

## 🔧 Django MVT Architecture Explained

### Model (models.py)
- Defines the `Task` model with fields for title, description, status, priority, due_date
- Includes helper methods for CSS classes and URL generation
- Handles database structure and data validation

### View (views.py)
- **TaskListView**: Displays all tasks
- **TaskDetailView**: Shows a single task
- **TaskCreateView**: Handles task creation
- **TaskUpdateView**: Handles task updates
- **TaskDeleteView**: Handles task deletion with confirmation

### Template (HTML files)
- **base.html**: Base template with navigation and footer
- **task_list.html**: Displays all tasks in a grid
- **task_detail.html**: Shows complete task information
- **task_form.html**: Reusable form for create/update
- **task_confirm_delete.html**: Delete confirmation page

## 📝 Code Highlights

### Django Forms
- Uses `ModelForm` to automatically generate form fields from the Task model
- Custom widgets for better user experience (date picker, textarea)
- Built-in validation with helpful error messages

### Class-Based Views
- Leverages Django's generic class-based views for less code
- Automatic form handling and validation
- Built-in success URL redirects

### URL Routing
- Clean, RESTful URL patterns
- Named URLs for easy reference in templates
- Organized with app-level and project-level URL configurations

## 🐛 Troubleshooting

### Port Already in Use
If port 8000 is already in use, run the server on a different port:
```bash
python manage.py runserver 8080
```

### Static Files Not Loading
If CSS doesn't appear, run:
```bash
python manage.py collectstatic
```

### Database Issues
If you encounter database errors, reset the database:
```bash
# Delete db.sqlite3 file
# Delete migrations folder in tasks app (except __init__.py)
python manage.py makemigrations
python manage.py migrate
```

## 📚 Learning Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/5.0/intro/tutorial01/)
- [Python Documentation](https://docs.python.org/3/)

## 🎓 Educational Value

This project demonstrates:
- Django MVT architecture
- CRUD operations with Django ORM
- Class-based views vs function-based views
- Django forms and validation
- Template inheritance and template tags
- Static file management
- URL routing and named URLs
- Responsive CSS design without frameworks

## 📄 License

This is an educational project created for learning purposes. Feel free to use and modify as needed.

## 👨‍💻 Author

Created as a beginner-friendly Django project demonstrating CRUD operations and MVT architecture.

---

**Happy Task Managing! 📝✨**
