"""Guarda las urls para redirigir vistas en la propia app"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_window, name='main_window'),
    path('<int:id_pregunta>', views.mostrar_pregunta, name='mostrar_pregunta'),
    path('<int:id_pregunta>/respuesta', views.add_respuesta, name='add_respuesta'),
    path('login', views.vista_login, name='vista_login'),
    path('logout', views.vista_logout, name='vista_logout')
]
