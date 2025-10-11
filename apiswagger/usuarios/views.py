from rest_framework import viewsets, status
from .models import Paciente
from .serializers import PacienteSerializer, CustomPacienteTokenObtainSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Tomar el ID desde el token
        paciente_id = self.request.auth.get("paciente_id")
        return Paciente.objects.filter(id=paciente_id)

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]

class PacienteLoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CustomPacienteTokenObtainSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
# class PacienteLoginView(APIView):
#     permission_classes = [AllowAny]

#     def post(self, request):
#         username = request.data.get('username')
#         password = request.data.get('password')

#         user = Paciente.objects.get(username=username)

#         try:
#             user = Paciente.objects.get(username=username)
#             if check_password(password, user.password):  # aquí comparamos con hash
#                 return Response({
#                 "status": "success",
#                 "nombre": user.nombre,
#                 "rol": "paciente"  # o el campo que tú definas
#             }, status=status.HTTP_200_OK)

#             else:
#                 return Response({"status": "error", "message": "Contraseña incorrecta"}, status=status.HTTP_401_UNAUTHORIZED)
#         except Paciente.DoesNotExist:
#             return Response({"status": "error", "message": "Usuario no encontrado"}, status=status.HTTP_404_NOT_FOUND)