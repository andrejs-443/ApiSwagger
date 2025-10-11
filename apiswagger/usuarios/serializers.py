from rest_framework import serializers
from .models import Paciente
from django.contrib.auth.hashers import make_password, check_password
from rest_framework_simplejwt.tokens import RefreshToken
import uuid

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = '__all__'
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

class CustomPacienteTokenObtainSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")

        try:
            paciente = Paciente.objects.get(username=username)
        except Paciente.DoesNotExist:
            raise serializers.ValidationError({"detail": "Usuario no encontrado"})

        if not check_password(password, paciente.password):
            raise serializers.ValidationError({"detail": "Contraseña incorrecta"})

        refresh = RefreshToken()
        access_token = refresh.access_token

        # ✅ Usa la clave 'sub' para compatibilidad
        refresh["sub"] = paciente.id
        refresh["username"] = paciente.username
        refresh["rol"] = "paciente"

        access_token["sub"] = paciente.id
        access_token["username"] = paciente.username
        access_token["rol"] = "paciente"

        return {
            "refresh": str(refresh),
            "access": str(access_token),
            "nombre": paciente.nombre,
            "id": paciente.id,
            "rol": "paciente",
        }