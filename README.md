# Django Project with MVT Architecture

A modern Django application built with PostgreSQL database and MVT (Model-View-Template) architecture pattern.

## Features

- **MVT Architecture**: Clean separation of concerns with Models, Views, and Templates
- **PostgreSQL Database**: Robust and scalable database solution
- **User Authentication**: Complete user registration and login system
- **Modern UI**: Bootstrap 5 with responsive design
- **Environment Configuration**: Secure configuration management
- **Development Tools**: Debug toolbar and comprehensive logging
- **Static File Management**: Optimized static and media file handling

## Project Structure

```
newproj/
├── core/                   # Core application
│   ├── models.py          # Base models with common fields
│   ├── views.py           # Base views and core app views
│   ├── forms.py           # Custom forms with Bootstrap styling
│   ├── admin.py           # Admin interface customization
│   └── urls.py            # Core app URL patterns
├── templates/             # HTML templates
│   ├── base.html          # Base template with navigation
│   ├── core/              # Core app templates
│   └── registration/      # Authentication templates
├── static/                # Static files
│   ├── css/               # Custom CSS styles
│   └── js/                # Custom JavaScript
├── newproj/               # Project settings
│   ├── settings.py        # Main settings configuration
│   └── urls.py            # Main URL configuration
├── requirements.txt       # Python dependencies
├── env.example           # Environment variables template
└── README.md             # Project documentation
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd newproj
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env file with your configuration
   ```

5. **Database setup**

   **Option A: PostgreSQL (Recommended)**
   ```bash
   # Install PostgreSQL and create database
   createdb django_project
   
   # Update .env file
   USE_POSTGRESQL=True
   DB_NAME=django_project
   DB_USER=your_username
   DB_PASSWORD=your_password
   ```

   **Option B: SQLite (Development)**
   ```bash
   # Use default SQLite configuration
   USE_POSTGRESQL=False
   ```

6. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

## Configuration

### Environment Variables

Create a `.env` file based on `env.example`:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Settings
USE_POSTGRESQL=False
DB_NAME=django_project
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=5432

# Static and Media Files
STATIC_URL=/static/
MEDIA_URL=/media/

# Email Settings (optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## MVT Architecture

### Models
- **BaseModel**: Abstract base model with common fields (created_at, updated_at, is_active, is_deleted)
- **TimeStampedModel**: Abstract model with timestamp fields
- Extensible for custom models

### Views
- **Base Views**: Generic base views for common operations
- **Core Views**: Home, About, Contact pages
- **Authentication Views**: Login, Register, Logout

### Templates
- **Base Template**: Common layout with navigation and footer
- **App Templates**: Specific templates for each app
- **Responsive Design**: Bootstrap 5 for mobile-friendly UI

## Development

### Adding New Apps

1. Create a new app:
   ```bash
   python manage.py startapp your_app_name
   ```

2. Add to INSTALLED_APPS in settings.py:
   ```python
   INSTALLED_APPS = [
       # ...
       'your_app_name',
   ]
   ```

3. Create models inheriting from BaseModel:
   ```python
   from core.models import BaseModel
   
   class YourModel(BaseModel):
       name = models.CharField(max_length=100)
       description = models.TextField()
   ```

4. Create views inheriting from base views:
   ```python
   from core.views import BaseListView, BaseDetailView
   
   class YourListView(BaseListView):
       model = YourModel
       template_name = 'your_app/list.html'
   ```

### Database Operations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Reset database (SQLite)
python manage.py flush

# Create superuser
python manage.py createsuperuser
```

### Static Files

```bash
# Collect static files
python manage.py collectstatic

# Run with static files
python manage.py runserver
```

## Production Deployment

1. **Update settings for production**:
   - Set `DEBUG=False`
   - Configure `ALLOWED_HOSTS`
   - Set secure `SECRET_KEY`
   - Enable HTTPS settings

2. **Database setup**:
   - Use PostgreSQL in production
   - Configure database connection
   - Run migrations

3. **Static files**:
   - Run `python manage.py collectstatic`
   - Configure web server (nginx, Apache)

4. **Web server**:
   - Use Gunicorn or uWSGI
   - Configure reverse proxy (nginx)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue in the repository.

