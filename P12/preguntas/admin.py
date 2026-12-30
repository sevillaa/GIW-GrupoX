"""Registra los modelos que queremos para la aplicacion"""

from django.contrib import admin
from .models import Pregunta, Respuesta

# Register your models here.

admin.site.register(Pregunta)
admin.site.register(Respuesta)
