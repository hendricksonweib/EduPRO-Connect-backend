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
        'is_active': True,
    }
)

user.set_password(password)
user.is_staff = True
user.is_superuser = True
user.is_active = True
user.role = 'ADMINISTRATIVO'
user.save()

if created:
    print(f"✅ Usuário {username} criado com sucesso.")
else:
    print(f"✅ Senha, permissões e status do usuário {username} atualizados.")
