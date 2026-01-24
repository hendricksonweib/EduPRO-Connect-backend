import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import User

username = 'admin'
password = '@Aa123456'
email = 'admin@edupro.com'

user, created = User.objects.get_or_create(
    username=username,
    defaults={
        'email': email,
        'role': 'ADMINISTRATIVO',
        'is_staff': True,
        'is_superuser': True,
    }
)

user.set_password(password)
if not created:
    user.is_staff = True
    user.is_superuser = True
    user.role = 'ADMINISTRATIVO'
user.save()

if created:
    print(f"✅ Usuário {username} criado com sucesso.")
else:
    print(f"✅ Senha e permissões do usuário {username} atualizadas.")
