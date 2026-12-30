"""Registra los formularios y sus propiedades"""

from django import forms

#Define los formularios que vamos a necesitar en la app

class NuevaPreguntaForm(forms.Form):
    """Se usara para la informacion de la nueva pregunta que se quiera añadir"""
    titulo = forms.CharField(max_length=250, label='Titulo')
    texto = forms.CharField(max_length=5000, label='Texto')

class NuevaRespuestaForm(forms.Form):
    """Registra el texto de la nueva respuesta"""
    texto = forms.CharField(max_length=5000, label='Respuesta')

class LoginForm(forms.Form):
    """Formulario para rellenar el login"""
    username = forms.CharField(max_length=150, label='Usuario')
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')
