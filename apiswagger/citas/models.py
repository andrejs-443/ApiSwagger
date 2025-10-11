# Create your models here.
from django.db import models
from usuarios.models import Paciente

class Cita(models.Model):
    fecha = models.DateField()
    hora = models.TimeField()
    doctor = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    paciente = models.ForeignKey(Paciente, on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=15, choices=[
        ('disponible', 'Disponible'),
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada')
    ], default='disponible')

    def __str__(self):
        return f"{self.fecha} {self.hora} - {self.doctor} ({self.estado})"
