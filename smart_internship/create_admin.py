import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.accounts.models import User

# Create admin user
email = 'admin@gmail.com'
password = 'admin'

# Check if user already exists
if not User.objects.filter(email=email).exists():
    user = User.objects.create_superuser(
        email=email,
        username='admin',
        password=password,
        role='admin'
    )
    print(f'✅ Admin user created successfully!')
    print(f'   Email: {email}')
    print(f'   Password: {password}')
else:
    print(f'⚠️ User with email {email} already exists.')
