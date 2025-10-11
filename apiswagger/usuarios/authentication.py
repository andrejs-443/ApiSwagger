# usuarios/authentication.py
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken
from usuarios.models import Paciente

class PacienteJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        try:
            user_id = validated_token.get("sub") or validated_token.get("user_id") or validated_token.get("id")
            return Paciente.objects.get(id=user_id)
        except Paciente.DoesNotExist:
            raise InvalidToken("Paciente no encontrado con este ID en el token")