from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "dev-secret-key" #KEY

# Configuración DB (SQLite local)
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, "data", "gmm.db")
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo para PYMES activos y en ejecucion 
# Modelos
class Activo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    ubicacion = db.Column(db.String(200))
    estado = db.Column(db.String(50), default="Operativo")
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

# Modelo para PYMES abiertas (Sin atender) Y cerradas (Ya atendidas)
class Orden(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(500), nullable=False)
    estado = db.Column(db.String(50), default="Abierta")
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

# Crear la base de datos si no existe
with app.app_context():
    os.makedirs(os.path.join(basedir, "data"), exist_ok=True)
    db.create_all()

    # Poblar con datos de ejemplo si está vacío
    if Activo.query.count() == 0:
        a1 = Activo(nombre="Compresor A1", ubicacion="Planta Norte", estado="Operativo")
        a2 = Activo(nombre="Generador G5", ubicacion="Zona Sur", estado="Mantenimiento")
        db.session.add_all([a1, a2])
        db.session.commit()

    if Orden.query.count() == 0:
        o1 = Orden(descripcion="Cambio de aceite - Compresor A1", estado="Abierta")
        o2 = Orden(descripcion="Inspección de válvula - Generador G5", estado="Cerrada")
        db.session.add_all([o1, o2])
        db.session.commit()

# Rutas
@app.route("/")
def index():
    total_activos = Activo.query.count()
    abiertas = Orden.query.filter_by(estado="Abierta").count()
    cerradas = Orden.query.filter_by(estado="Cerrada").count()
    return render_template("index.html", total=total_activos, abiertas=abiertas, cerradas=cerradas)

# Activos
@app.route("/activos")
def lista_activos():
    activos = Activo.query.order_by(Activo.id).all()
    return render_template("activos.html", activos=activos)

@app.route("/agregar_activo", methods=["POST"])
def agregar_activo():
    nombre = request.form.get("nombre", "").strip()
    ubicacion = request.form.get("ubicacion", "").strip()
    if not nombre:
        flash("El nombre del activo es obligatorio.", "error")
        return redirect(url_for("lista_activos"))
    nuevo = Activo(nombre=nombre, ubicacion=ubicacion)
    db.session.add(nuevo)
    db.session.commit()
    flash("Activo agregado correctamente.", "success")
    return redirect(url_for("lista_activos"))

# Órdenes
@app.route("/ordenes")
def lista_ordenes():
    ordenes = Orden.query.order_by(Orden.id.desc()).all()
    return render_template("ordenes.html", ordenes=ordenes)

@app.route("/crear_orden", methods=["POST"])
def crear_orden():
    descripcion = request.form.get("descripcion", "").strip()
    if not descripcion:
        flash("La descripción es obligatoria.", "error")
        return redirect(url_for("lista_ordenes"))
    nueva = Orden(descripcion=descripcion)
    db.session.add(nueva)
    db.session.commit()
    flash("Orden creada.", "success")
    return redirect(url_for("lista_ordenes"))

@app.route("/cerrar_orden/<int:orden_id>")
def cerrar_orden(orden_id):
    orden = Orden.query.get_or_404(orden_id)
    orden.estado = "Cerrada"
    db.session.commit()
    flash("Orden cerrada.", "success")
    return redirect(url_for("lista_ordenes"))

if __name__ == "__main__":
    app.run(debug=True)
