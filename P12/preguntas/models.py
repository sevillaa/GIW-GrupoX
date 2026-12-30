"""Informacion de los modelos que se usaran para la app"""

from django.db import models
from django.conf import settings

# Create your models here.

class Pregunta(models.Model):
    """Modelado de datos de las preguntas para la BD"""
    id = models.BigAutoField(primary_key=True)
    titulo = models.CharField(max_length=250)
    texto = models.CharField(max_length=5000)
    fecha = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def num_respuestas(self):
        """Devuelve la cantidad de respuestas para un pregunta"""
        return self.respuesta_set.count()

    def __str__(self):
        cant = self.num_respuestas()
        return f"{self.titulo} {self.fecha} {self.autor} {cant}"




class Respuesta(models.Model):
    """Modelado de datos para las respuestas en la BD"""
    id = models.BigAutoField(primary_key=True)
    texto = models.CharField(max_length=5000)
    fecha = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.autor} - {self.texto}"
