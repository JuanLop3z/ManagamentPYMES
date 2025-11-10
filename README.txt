Proyecto GMM_PYMES

GMM_PYMES es una aplicación web desarrollada con Python (Flask) y SQLite, diseñada para ayudar a pequeñas y medianas empresas 
a gestionar de forma sencilla sus activos, órdenes de trabajo y mantenimiento general.El objetivo principal es ofrecer
 una herramienta ligera, local y fácil de implementar, sin necesidad de infraestructura compleja o servidores externos.

Este proyecto se desarrolló con un enfoque práctico, aplicando conceptos de entornos virtuales, instalación de dependencias,
organización de carpetas y ejecución de un servidor local Flask, todo desde Windows PowerShell.


Requerimientos del Sistema

Sistema operativo: Windows 10 o superior
Python: versión 3.11 (recomendada)
Entorno virtual: venv
Librerías principales:
Flask
Flask-SQLAlchemy


Instalación y Configuración del Entorno

1. Crear el entorno del proyecto:
cd $env:USERPROFILE\Documents
mkdir GMM_PYMES
cd GMM_PYMES
python -m venv venv

2. Activar el entorno virtual:
Si PowerShell bloquea la ejecución de scripts, se debe permitirlo temporalmente:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Luego activar:
.\venv\Scripts\Activate

3. Actualizar pip (opcional):
python -m pip install --upgrade pip

4. Instalar Flask y dependencias:
pip install flask flask_sqlalchemy

5. Guardar dependencias en un archivo de requisitos:
pip freeze > requirements.txt



Estructura del Proyecto
GMM_PYMES/
│
├── venv/                   # Entorno virtual
├── app.py                  # Archivo principal de la aplicación Flask
├── requirements.txt         # Dependencias del proyecto
├── README.txt               # Documentación del proyecto
│
├── templates/               # Archivos HTML
│   ├── base.html
│   ├── index.html
│   ├── activos.html
│   └── ordenes.html
│
├── static/                  # Archivos estáticos (CSS, imágenes)
│   └── style.css
│
└── data/                    # Carpeta para almacenar bases de datos u otros datos




Estructura del Código Principal (app.py)
El archivo app.py contiene la configuración básica del servidor y las rutas principales:

Ruta / → Página de inicio
Ruta /activos → Visualización y gestión de activos
Ruta /ordenes → Gestión de órdenes de trabajo
Base de datos: Se usa SQLite mediante SQLAlchemy
- Cada ruta está vinculada a un archivo HTML dentro de la carpeta templates,
y el diseño visual está definido en static/style.css.




Ejecución del Proyecto

Para ejecutar la aplicación:
(venv) PS C:\Users\User\Documents\GMM_PYMES> python app.py

El servidor Flask iniciará en modo desarrollo y mostrará un mensaje como el siguiente:
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000

Luego, basta con abrir un navegador y acceder a:
http://127.0.0.1:5000

Allí podrás navegar entre las secciones Inicio, Activos y Órdenes, 
comprobando la correcta conexión entre las vistas HTML y el backend Flask.


Autor

Desarrollado por: Juan Sebastian Lopez Galindo 
Versión del documento: 1.0
Fecha: 1 de noviembre de 2025