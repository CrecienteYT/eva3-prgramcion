from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    habilitada = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

    @property
    def esta_reservada(self):
        ahora = timezone.now()
        return self.reservas.filter(inicio__lte=ahora, termino__gt=ahora).exists()
    

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, related_name="reservas")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    inicio = models.DateTimeField()
    termino = models.DateTimeField()
    rut = models.CharField(max_length=12)

    def __str__(self):
        return f"{self.sala.nombre} reservada por {self.usuario.username}"
