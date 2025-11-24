import os
from pathlib import Path
from dotenv import load_dotenv
from django.contrib.auth import get_user_model

# Load environment variables from .env
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(env_path)

# Get credentials from .env (with sensible defaults)
username = os.getenv('ADMIN_USERNAME')
email = os.getenv('ADMIN_EMAIL')
password = os.getenv('ADMIN_PASSWORD')

User = get_user_model()

# Create superuser if it doesn't exist
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"✓ Superuser created: {username}")
    print(f"  Email: {email}")
    print(f"  Access admin at: http://127.0.0.1:8000/admin/")
else:
    print(f"! Superuser '{username}' already exists.")
    print(f"  To change password, run: python manage.py changepassword {username}")
