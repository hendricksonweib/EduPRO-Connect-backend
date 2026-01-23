from rest_framework import serializers
from .models import User, Permission, Role, UserRole

class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'avatar', 'role', 'password']
        read_only_fields = ['id']
        extra_kwargs = {
            'first_name': {'required': False, 'allow_blank': True},
            'last_name': {'required': False, 'allow_blank': True},
            'avatar': {'required': False},
            'email': {'required': False},
        }

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        if password:
            instance.set_password(password)
        
        return super().update(instance, validated_data)

class UserCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating User with password handling"""
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'avatar', 'role', 'password']
        extra_kwargs = {
            'first_name': {'required': False, 'allow_blank': True},
            'last_name': {'required': False, 'allow_blank': True},
            'avatar': {'required': False},
            'email': {'required': False},
        }

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class PermissionSerializer(serializers.ModelSerializer):
    """Serializer para Permissões"""
    class Meta:
        model = Permission
        fields = '__all__'


class RoleSerializer(serializers.ModelSerializer):
    """Serializer para Papéis/Funções"""
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_ids = serializers.PrimaryKeyRelatedField(
        queryset=Permission.objects.all(),
        source='permissions',
        write_only=True,
        many=True,
        required=False
    )
    permission_count = serializers.IntegerField(source='permissions.count', read_only=True)
    
    class Meta:
        model = Role
        fields = '__all__'


class UserRoleSerializer(serializers.ModelSerializer):
    """Serializer para associação de usuários com papéis"""
    user_username = serializers.ReadOnlyField(source='user.username')
    user_email = serializers.ReadOnlyField(source='user.email')
    role_name = serializers.ReadOnlyField(source='role.name')
    assigned_by_username = serializers.ReadOnlyField(source='assigned_by.username')
    
    class Meta:
        model = UserRole
        fields = '__all__'


class RoleMatrixSerializer(serializers.Serializer):
    """Serializer para matriz de permissões (exibição)"""
    roles = RoleSerializer(many=True)
    permissions = PermissionSerializer(many=True)
    matrix = serializers.DictField()
