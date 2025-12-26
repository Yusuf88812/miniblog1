
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from users.models import Profile

User = get_user_model()

def fix_profiles():
    users = User.objects.all()
    for user in users:
        if not hasattr(user, 'profile'):
            print(f"Creating missing profile for {user.username}")
            Profile.objects.create(user=user)
        else:
            print(f"Profile exists for {user.username}")

def create_data():
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        print("Superuser 'admin' created.")
    else:
        print("Superuser 'admin' already exists.")
    
    # Check for categories in a separate script or just assume done
    from blog.models import Category
    categories = ['Technology', 'Lifestyle', 'Travel', 'Food']
    for cat_name in categories:
        Category.objects.get_or_create(name=cat_name)
    print("Categories checked.")

if __name__ == '__main__':
    create_data()
    fix_profiles()
