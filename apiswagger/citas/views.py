from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Cita
from .serializers import CitaSerializer
from usuarios.models import Paciente  # 👈 Asegúrate de que esto sea correcto

class CitaViewSet(viewsets.ModelViewSet):
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer
    permission_classes = [IsAuthenticated]

    def get_paciente_actual(self, request):
        """
        Intenta obtener el Paciente basado en el ID del JWT (request.user.id).
        """
        try:
            return Paciente.objects.get(id=request.user.id)
        except Paciente.DoesNotExist:
            return None

    @action(detail=False, methods=['get'], url_path='pendientes')
    def citas_pendientes(self, request):
        paciente = self.get_paciente_actual(request)
        if not paciente:
            return Response({'error': 'Paciente no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        citas = Cita.objects.filter(paciente=paciente, estado='pendiente')
        serializer = self.get_serializer(citas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['put'], url_path='confirmar')
    def confirmar_cita(self, request, pk=None):
        paciente = self.get_paciente_actual(request)
        if not paciente:
            return Response({'error': 'Paciente no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        try:
            cita = Cita.objects.get(pk=pk, paciente=paciente, estado='pendiente')
        except Cita.DoesNotExist:
            return Response({'error': 'Cita no encontrada o no está pendiente'}, status=status.HTTP_404_NOT_FOUND)

        cita.estado = 'confirmada'
        cita.save()
        return Response({'mensaje': 'Cita confirmada exitosamente'})

    @action(detail=False, methods=['get'], url_path='disponibles')
    def citas_disponibles(self, request):
        citas = Cita.objects.filter(estado='disponible', paciente__isnull=True)
        serializer = self.get_serializer(citas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['put'], url_path='tomar')
    def tomar_cita(self, request, pk=None):
        paciente = self.get_paciente_actual(request)
        if not paciente:
            return Response({'error': 'Paciente no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        try:
            cita = Cita.objects.get(pk=pk, estado='disponible', paciente__isnull=True)
        except Cita.DoesNotExist:
            return Response({'error': 'Cita no disponible'}, status=status.HTTP_404_NOT_FOUND)

        cita.paciente = paciente
        cita.estado = 'pendiente'
        cita.save()
        return Response({'mensaje': 'Cita tomada exitosamente'})