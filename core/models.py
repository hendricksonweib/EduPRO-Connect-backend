from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMINISTRATIVO', 'Administrativo'),
        ('OPERACIONAL', 'Operacional'),
        ('FINANCEIRO', 'Financeiro'),
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, help_text="User's profile picture")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='OPERACIONAL')


class Permission(models.Model):
    """Permissões disponíveis no sistema"""
    CATEGORY_CHOICES = [
        ('academic', 'Acadêmico'),
        ('financial', 'Financeiro'),
        ('administrative', 'Administrativo'),
        ('calendar', 'Calendário'),
    ]
    
    code = models.CharField(max_length=100, unique=True, help_text="Código único da permissão (ex: students.view)")
    name = models.CharField(max_length=200, help_text="Nome descritivo da permissão")
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Permissão'
        verbose_name_plural = 'Permissões'
        ordering = ['category', 'code']
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Role(models.Model):
    """Papéis/Funções com conjunto de permissões"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    permissions = models.ManyToManyField(Permission, related_name='roles', blank=True)
    is_system_role = models.BooleanField(default=False, help_text="Papéis do sistema não podem ser deletados")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Papel/Função'
        verbose_name_plural = 'Papéis/Funções'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class UserRole(models.Model):
    """Associação de usuários com papéis"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='user_assignments')
    assigned_at = models.DateTimeField(auto_now_add=True)
    assigned_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='role_assignments_made')
    
    class Meta:
        unique_together = ['user', 'role']
        verbose_name = 'Papel do Usuário'
        verbose_name_plural = 'Papéis dos Usuários'
    
    def __str__(self):
        return f"{self.user.username} - {self.role.name}"
