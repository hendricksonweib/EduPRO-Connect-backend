#!/bin/bash
# Script de inicialização para o Render

echo "🚀 Iniciando processo de deploy..."

# 1. Executar migrações do banco de dados
echo "🔄 Rodando migrações..."
python manage.py migrate --noinput

# 2. Criar ou atualizar o superusuário admin automaticamente
echo "👤 Configurando usuário administrador..."
python manage.py shell << END
from core.models import User
import os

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
    print(f"✅ Usuário {username} já existe. Senha e permissões atualizadas.")
END

# 3. Popular dados iniciais (opcional - remova se já tiver dados reais)
# echo "📊 Populando banco de dados com dados iniciais..."
# python manage.py shell < populate_db.py

echo "🏎️ Iniciando servidor Gunicorn..."
gunicorn --bind 0.0.0.0:10000 config.wsgi:application
