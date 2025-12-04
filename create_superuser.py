import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rems_project.settings')
django.setup()

from users.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superuser 'admin' created with password 'admin123'.")
else:
    print("Superuser 'admin' already exists.")
