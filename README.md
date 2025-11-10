# 🧰 GMM_PYMES

**GMM_PYMES** es una aplicación web desarrollada con **Python (Flask)** y **SQLite**, diseñada para ayudar a **pequeñas y medianas empresas (PYMES)** a gestionar de forma sencilla sus **activos**, **órdenes de trabajo** y **mantenimiento general**.

El objetivo principal es ofrecer una herramienta **ligera, local y fácil de implementar**, sin necesidad de infraestructura compleja o servidores externos.

Este proyecto se desarrolló con un enfoque **práctico y educativo**, aplicando conceptos como:

- Creación y uso de **entornos virtuales (venv)**
- Instalación y gestión de **dependencias**
- Organización de carpetas en un entorno **Flask**
- Ejecución de un **servidor local** desde **Windows PowerShell**

---

## 🖥️ Requerimientos del Sistema

| Componente                | Requerimiento              |
| ------------------------- | -------------------------- |
| **Sistema operativo**     | Windows 10 o superior      |
| **Python**                | Versión 3.11 (recomendada) |
| **Entorno virtual**       | venv                       |
| **Librerías principales** | Flask, Flask-SQLAlchemy    |

---

## ⚙️ Instalación y Configuración del Entorno

### 1. Crear el entorno del proyecto

```powershell
cd $env:USERPROFILE\Documents
mkdir GMM_PYMES
cd GMM_PYMES
python -m venv venv
```

### 2. Activar el entorno virtual

Si PowerShell bloquea la ejecución de scripts, se debe permitirlo temporalmente:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Luego activar el entorno:

```powershell
.\venv\Scripts\Activate
```

### 3. Actualizar `pip` (opcional)

```powershell
python -m pip install --upgrade pip
```

### 4. Instalar Flask y dependencias

```powershell
pip install flask flask_sqlalchemy
```

### 5. Guardar dependencias en un archivo de requisitos

```powershell
pip freeze > requirements.txt
```

---

## 📁 Estructura del Proyecto

```
GMM_PYMES/
│
├── venv/                   # Entorno virtual
├── app.py                  # Archivo principal de la aplicación Flask
├── requirements.txt         # Dependencias del proyecto
├── README.md                # Documentación del proyecto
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
```

---

## 🧩 Estructura del Código Principal (`app.py`)

El archivo `app.py` contiene la configuración del servidor y las rutas principales:

| Ruta       | Descripción                        |
| ---------- | ---------------------------------- |
| `/`        | Página de inicio                   |
| `/activos` | Visualización y gestión de activos |
| `/ordenes` | Gestión de órdenes de trabajo      |

- Base de datos: **SQLite** mediante **SQLAlchemy**
- Cada ruta está vinculada a un archivo HTML en la carpeta **templates/**
- El diseño visual se define en **static/style.css**

---

## 🚀 Ejecución del Proyecto

Para ejecutar la aplicación:

```powershell
(venv) PS C:\Users\User\Documents\GMM_PYMES> python app.py
```

El servidor Flask se iniciará en modo desarrollo y mostrará algo como:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Luego, abre tu navegador y accede a:
👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

Podrás navegar entre las secciones **Inicio**, **Activos** y **Órdenes**, comprobando la correcta conexión entre las vistas HTML y el backend Flask.

---

## 👨‍💻 Autor

**Desarrollado por:** Juan Sebastián López Galindo
**Versión del documento:** 1.0
**Fecha:** 1 de noviembre de 2025
