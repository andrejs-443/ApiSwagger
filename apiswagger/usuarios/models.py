# Create your models here.
from django.db import models

class Paciente(models.Model):
    nombre = models.CharField(max_length=150)
    celular = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.nombre

    @property
    def is_authenticated(self):
        return True