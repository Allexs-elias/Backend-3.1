from django.contrib.auth.models import User
from rest_framework import serializers


class RegistroSerializer(serializers.ModelSerializer):
    # write_only=True significa que el password se puede enviar
    # pero NUNCA se devuelve en ninguna respuesta
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Ese nombre de usuario ya está en uso.")
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Ese correo ya está registrado.")
        return value

    def create(self, validated_data):
        # create_user() cifra la contraseña automáticamente.
        # NUNCA usamos User.objects.create() porque ese guarda
        # la contraseña en texto plano.
        usuario = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return usuario


class PerfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']