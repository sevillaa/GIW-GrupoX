"""Vistas y logica de la aplicacion"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_GET, require_POST, require_http_methods
from django.contrib.auth import authenticate, login, logout
from preguntas.models import Pregunta, Respuesta
from preguntas.forms import NuevaPreguntaForm, NuevaRespuestaForm, LoginForm

# Create your views here.



@require_http_methods(["GET", "POST"])
def main_window(request):
    """Redirige dependiendo de si es un get o post para hacer el codigo mas ligero"""
    if request.method == 'GET':
        return main_window_get(request)

    return main_window_post(request)


@require_GET
def main_window_get(request):
    """Muestra todas las preguntas ordenadas de nuevas a antiguas"""
    return show_main_window(request, NuevaPreguntaForm())


@require_POST
@login_required
def main_window_post(request):
    """Gestiona el añadir una nueva pregunta a la BD en base a usuario, titulo y texto"""

    form = NuevaPreguntaForm(request.POST)
    if not form.is_valid():
        return show_main_window(request, form)

    Pregunta.objects.create(
        titulo = form.cleaned_data['titulo'],
        texto = form.cleaned_data['texto'],
        autor = request.user
        )
    return redirect('main_window')


@require_GET
@login_required
def mostrar_pregunta(request, id_pregunta):
    """Muestra una pregunta con todos sus atributos, siempre que exista"""
    return show_mostrar_pregunta(request, id_pregunta, NuevaRespuestaForm())

@require_POST
@login_required
def add_respuesta(request, id_pregunta):
    """Se encarga de añadir una respuesta a la pregunta correspondiente"""


    form = NuevaRespuestaForm(request.POST)

    if not form.is_valid():
        return show_mostrar_pregunta(request, id_pregunta, form)

    Respuesta.objects.create(
        texto = form.cleaned_data['texto'],
        autor = request.user,
        pregunta = get_object_or_404(Pregunta, id=id_pregunta)
    )

    return redirect('mostrar_pregunta', id_pregunta=id_pregunta)

@require_http_methods(["GET", "POST"])
def vista_login(request):
    """Redirige dependiendo del metodo"""
    if request.method == 'GET':
        return vista_login_get(request)

    return vista_login_post(request)

@require_GET
def vista_login_get(request):
    """Dibuja la pagina de login"""
    return render(request, 'preguntas/vista_login.html', {'form':LoginForm()})

@require_POST
def vista_login_post(request):
    """Hace el login del usuario pero no añade a la BD"""

    form = LoginForm(request.POST)

    if not form.is_valid():
        return render(request, 'preguntas/vista_login.html', {'form':form})

    usuario = form.cleaned_data['username']
    contrasena = form.cleaned_data['password']


    user = authenticate(request,username=usuario, password=contrasena)

    if user: #Mira si la autenticacion ha funcionado
        login(request, user)
        return redirect('main_window')

    return render(request, 'preguntas/vista_login.html',
        {'form':LoginForm(), 'error': 'Usuario o contraseña incorrectos'},
    )

@require_POST
@login_required
def vista_logout(request):
    """Hace logout"""
    logout(request)
    return redirect('main_window')



def show_main_window(request, form):
    """Metodo generico que redirige a main_window (para aligerar codigo)"""
    preguntas = Pregunta.objects.order_by('-fecha', '-id')
    contexto = {'preguntas': preguntas, 'form':form}
    return render(request, 'preguntas/main_window.html', contexto)

def show_mostrar_pregunta(request, id_pregunta, form):
    """Metodo generico que redirige a mostrar_pregunta (para aligerar el codigo)"""
    pregunta = get_object_or_404(Pregunta, id=id_pregunta)
    respuestas=Respuesta.objects.filter(pregunta=pregunta).order_by('-fecha', '-id')
    contexto = {'pregunta':pregunta, 'respuestas':respuestas, 'form':form}
    return render(request, 'preguntas/mostrar_pregunta.html', contexto)
