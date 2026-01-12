# Smart Internship Management System

A Django-based internship management platform for institutions, coordinators, students, and trainers.

## Project Structure

- `config/` - Main project configuration
- `apps/` - Django applications
  - `accounts/` - User authentication & management
  - `institutions/` - Institution management
  - `coordinators/` - Coordinator management
  - `students/` - Student management
  - `internships/` - Internship management
  - `trainers/` - Trainer management
  - `reports/` - Reports & analytics
- `core/` - Core utilities
- `static/` - Static files (CSS, JS, images)
- `media/` - User-uploaded files
- `templates/` - HTML templates

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Start the server:
   ```bash
   python manage.py runserver
   ```
