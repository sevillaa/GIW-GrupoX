"""
Asignatura: GIW
Práctica 10
Grupo: 10
Autores:  Miguel Sevilla Benito, Izan de Vega López,
            Adrián Muñoz Rodríguez, Israel Suárez Fraile, Oier Osorio Illarramendi

Declaramos que esta solución es fruto exclusivamente de nuestro trabajo personal. No hemos
sido ayudados por ninguna otra persona o sistema automático ni hemos obtenido la solución
de fuentes externas, y tampoco hemos compartido nuestra solución con otras personas
de manera directa o indirecta. Declaramos además que no hemos realizado de manera
deshonesta ninguna otra actividad que pueda mejorar nuestros resultados ni perjudicar los
resultados de los demás.
"""
import secrets
from urllib.parse import urlencode
import base64
import json
import requests
from flask import Flask, request, render_template, session, abort

# Resto de importaciones


app = Flask(__name__,
            static_folder='static',      # Ficheros estáticos
            template_folder='templates') # Plantillas


# Credenciales
CLIENT_ID = 'PONER CLIENT_ID'
CLIENT_SECRET = 'PONER CLIENT_SECRET'

REDIRECT_URI = 'http://localhost:5000/token'

# Fichero de descubrimiento para obtener el 'authorization endpoint' y el
# 'token endpoint'
DISCOVERY_DOC = 'https://accounts.google.com/.well-known/openid-configuration'


@app.route('/login_google', methods=['GET'])
def login_google():
    """Muestra la página con el enlace para autenticarse"""
    #Obtiene la URL de autorización desde el documento de descubrimiento
    respuesta = requests.get(DISCOVERY_DOC, timeout = 5)
    if respuesta.status_code != 200:
        abort(500, "Error al obtener el documento de descubrimiento")
    endpoints = respuesta.json()
    auth_endpoint = endpoints["authorization_endpoint"]
    #Genera el token y lo guarda en sesión para validarlo al volver
    token_csrf = secrets.token_urlsafe(32)
    session["state"] = token_csrf

    parametros = {
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email",
        "state": token_csrf,
    }

    url_google = f"{auth_endpoint}?{urlencode(parametros)}"
    return render_template('login.html', url= url_google)

@app.route('/token', methods=['GET'])
def token():
    """Canjea el código de Google por el id_token y muestra la página de bienvenida"""
    #Recupera el código temporal y saca el state de sesión
    codigo = request.args.get("code")
    state_recibido = request.args.get("state")
    state_guardado = session.pop("state", None)

    if not state_recibido or state_guardado != state_recibido:
        abort(400, "El token de estado no coincide")

    if not codigo:
        abort(400, "El código de autorización no se ha recibido")
    #Consulta el documento de descubrimiento para sacar el endpoint de tokens
    respuesta = requests.get(DISCOVERY_DOC, timeout = 5)
    if respuesta.status_code != 200:
        abort(500, "Error al obtener el documento de descubrimiento")
    endpoints = respuesta.json()
    token_endpoint = endpoints["token_endpoint"]
    datos = {
        "code": codigo,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code",
    }

    respuesta = requests.post(token_endpoint, data = datos, timeout = 5)
    if respuesta.status_code != 200:
        abort(400, "Error al canjear el codigo")
    id_token = respuesta.json().get("id_token")
    if not id_token:
        abort(400, "No se ha encontrado token")
    #No hace falta validar la firma, solo decodificar el payload con el padding '='
    partes = id_token.split(".")
    if len(partes) != 3:
        abort(400, "Formato de token no válido")
    payload = partes[1]
    resto = len(payload) % 4
    if resto != 0:
        payload += "=" * (4 - resto)
    datos_usuario = json.loads(base64.urlsafe_b64decode(payload).decode("utf-8"))
    email = datos_usuario.get("email")
    if not email:
        abort(400, "No se ha conseguido obtener el email")
    return render_template('bienvenida.html', email = email)


if __name__ == '__main__':
    app.config['TESTING'] = True
    app.config['SECRET_KEY'] = 'giw_clave_secreta'
    app.run(debug=True)
