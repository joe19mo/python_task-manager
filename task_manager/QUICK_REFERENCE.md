# Task Manager - Quick Reference Guide

## 🚀 Quick Start Commands

### Start the Application
```bash
# 1. Navigate to project directory
cd c:\alx_project\task_manager

# 2. Activate virtual environment
.\venv\Scripts\activate

# 3. Run the server
python manage.py runserver

# 4. Open browser to: http://127.0.0.1:8000/
```

### Create Sample Data
```bash
# Run this to populate the database with 5 sample tasks
python create_sample_data.py
```

### Create Admin User (Optional)
```bash
python manage.py createsuperuser
# Then access admin at: http://127.0.0.1:8000/admin/
```

## 📁 Project Structure Overview

```
task_manager/
├── tasks/                          # Main application
│   ├── models.py                  # Task model (database)
│   ├── views.py                   # CRUD logic
│   ├── forms.py                   # Task form
│   ├── urls.py                    # URL routing
│   ├── admin.py                   # Admin config
│   ├── templates/                 # HTML files
│   │   ├── base.html             # Base template
│   │   └── tasks/                # Task templates
│   └── static/css/               # CSS files
│       └── style.css             # Main stylesheet
├── task_manager/                  # Project config
│   ├── settings.py               # Django settings
│   └── urls.py                   # Root URLs
├── manage.py                      # Django CLI
├── db.sqlite3                     # Database
├── requirements.txt               # Dependencies
└── README.md                      # Full documentation
```

## 🔗 Application URLs

| Feature | URL |
|---------|-----|
| Home (Task List) | http://127.0.0.1:8000/ |
| Create New Task | http://127.0.0.1:8000/task/create/ |
| View Task Details | http://127.0.0.1:8000/task/[ID]/ |
| Edit Task | http://127.0.0.1:8000/task/[ID]/update/ |
| Delete Task | http://127.0.0.1:8000/task/[ID]/delete/ |
| Admin Panel | http://127.0.0.1:8000/admin/ |

## 📝 Task Model Fields

| Field | Type | Required | Choices |
|-------|------|----------|---------|
| title | Text (200 chars) | ✅ Yes | - |
| description | Long text | ❌ No | - |
| status | Choice | ✅ Yes | Pending, In Progress, Completed |
| priority | Choice | ✅ Yes | Low, Medium, High |
| due_date | Date | ❌ No | - |
| created_at | DateTime | Auto | - |
| updated_at | DateTime | Auto | - |

## 🎨 Status & Priority Colors

### Status
- 🟡 **Pending**: Yellow/Amber
- 🔵 **In Progress**: Blue
- 🟢 **Completed**: Green

### Priority
- 🟢 **Low**: Light Green
- 🟡 **Medium**: Amber
- 🔴 **High**: Red

## 💡 Common Django Commands

```bash
# Database
python manage.py makemigrations    # Create migrations
python manage.py migrate           # Apply migrations
python manage.py showmigrations    # Show migration status

# Development
python manage.py runserver         # Start dev server
python manage.py runserver 8080    # Run on different port

# Admin
python manage.py createsuperuser   # Create admin user

# Shell
python manage.py shell             # Django Python shell

# Static Files
python manage.py collectstatic     # Collect static files
```

## 🔧 Customization Tips

### Change Colors
Edit `tasks/static/css/style.css` - look for CSS variables at the top:
```css
:root {
    --primary-color: #4f46e5;  /* Change this */
    --status-pending: #fbbf24;
    /* etc... */
}
```

### Add New Fields to Task
1. Edit `tasks/models.py` - add field to Task model
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Update `tasks/forms.py` to include new field
5. Update templates to display new field

### Modify Templates
- **Layout**: Edit `tasks/templates/base.html`
- **Home Page**: Edit `tasks/templates/tasks/task_list.html`
- **Task Details**: Edit `tasks/templates/tasks/task_detail.html`
- **Forms**: Edit `tasks/templates/tasks/task_form.html`

## 🐛 Troubleshooting

### Server won't start
```bash
# Check if port 8000 is in use
python manage.py runserver 8080  # Use different port
```

### CSS not loading
```bash
# Clear browser cache or hard refresh (Ctrl + F5)
# Check static files configuration in settings.py
```

### Database errors
```bash
# Reset database (WARNING: deletes all data)
# 1. Delete db.sqlite3
# 2. Delete tasks/migrations/*.py (keep __init__.py)
# 3. Run: python manage.py makemigrations
# 4. Run: python manage.py migrate
```

### Import errors
```bash
# Make sure virtual environment is activated
.\venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

## 📚 File Purposes

| File | What It Does |
|------|--------------|
| `models.py` | Defines database structure (Task model) |
| `views.py` | Handles requests and responses (CRUD logic) |
| `forms.py` | Creates and validates forms |
| `urls.py` | Maps URLs to views |
| `admin.py` | Configures Django admin panel |
| `settings.py` | Project configuration |
| `base.html` | Template that other templates extend |
| `style.css` | All visual styling |

## ✅ Features Checklist

- ✅ Create tasks with title, description, priority, status, due date
- ✅ View all tasks in a responsive grid layout
- ✅ View individual task details
- ✅ Edit existing tasks
- ✅ Delete tasks with confirmation
- ✅ Filter tasks by status (via statistics)
- ✅ Color-coded priority and status badges
- ✅ Responsive design (works on mobile)
- ✅ Admin panel for advanced management
- ✅ Form validation with error messages

## 🎓 Learning Path

1. **Start Here**: Read `README.md` for full overview
2. **Understand Models**: Study `tasks/models.py`
3. **Learn Views**: Review `tasks/views.py`
4. **Explore Templates**: Check HTML files in `templates/`
5. **Study Forms**: Look at `tasks/forms.py`
6. **URL Routing**: Understand `tasks/urls.py`
7. **Styling**: Explore `static/css/style.css`

## 🔗 Useful Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/5.0/intro/tutorial01/)
- [Python Documentation](https://docs.python.org/3/)
- [CSS Guide](https://developer.mozilla.org/en-US/docs/Web/CSS)

---

**Need Help?** Check the full [README.md](file:///c:/alx_project/task_manager/README.md) for detailed instructions!
