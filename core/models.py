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


