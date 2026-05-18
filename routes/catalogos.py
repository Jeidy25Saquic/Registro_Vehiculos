"""
Rutas para administración de catálogos.
Cubre: Color, Departamento, TipoPersona, TipoVehiculo, Uso, Marca, Linea.
"""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from config.database import db
from models.color import Color
from models.linea import Linea
from models.marca import Marca
from models.tipo_vehiculo import TipoVehiculo
from models.uso import Uso
from models.municipio import Municipio
from models.departamento import Departamento
from models.tipo_persona import TipoPersona
bp = Blueprint("catalogos", __name__, url_prefix="/catalogos")


@bp.route("/")
def index():
    data = {
        "colores":       Color.query.order_by(Color.nombre).all(),
        "departamentos": Departamento.query.order_by(Departamento.nombre).all(),
        "tipos_persona": TipoPersona.query.order_by(TipoPersona.nombre).all(),
        "tipos_vehiculo":TipoVehiculo.query.order_by(TipoVehiculo.nombre).all(),
        "usos":          Uso.query.order_by(Uso.nombre).all(),
        "marcas":        Marca.query.order_by(Marca.nombre).all(),
        "lineas":        Linea.query.join(Marca).order_by(Marca.nombre, Linea.nombre).all(),
    }
    return render_template("catalogos/index.html", **data)


# ── helpers genéricos ──────────────────────────────────────────────────────────

def _agregar(modelo, campos, redirect_to="catalogos.index"):
    try:
        obj = modelo(**campos)
        db.session.add(obj)
        db.session.commit()
        flash("Registro agregado correctamente.", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error: {str(e)}", "danger")
    return redirect(url_for(redirect_to) + f"#{modelo.__tablename__}")


def _eliminar(modelo, pk_field, pk_value):
    try:
        obj = modelo.query.get_or_404(pk_value)
        db.session.delete(obj)
        db.session.commit()
        flash("Registro eliminado.", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"No se puede eliminar (puede tener registros asociados): {str(e)}", "danger")
    return redirect(url_for("catalogos.index") + f"#{modelo.__tablename__}")


# ── Color ──────────────────────────────────────────────────────────────────────
@bp.route("/color/agregar", methods=["POST"])
def color_agregar():
    return _agregar(Color, {"nombre": request.form["nombre"].strip()})

@bp.route("/color/eliminar/<int:pk>", methods=["POST"])
def color_eliminar(pk):
    return _eliminar(Color, "id_color", pk)


# ── Departamento ───────────────────────────────────────────────────────────────
@bp.route("/departamento/agregar", methods=["POST"])
def departamento_agregar():
    return _agregar(Departamento, {"nombre": request.form["nombre"].strip()})

@bp.route("/departamento/eliminar/<int:pk>", methods=["POST"])
def departamento_eliminar(pk):
    return _eliminar(Departamento, "id_departamento", pk)


# ── TipoPersona ────────────────────────────────────────────────────────────────
@bp.route("/tipo-persona/agregar", methods=["POST"])
def tipo_persona_agregar():
    return _agregar(TipoPersona, {"nombre": request.form["nombre"].strip()})

@bp.route("/tipo-persona/eliminar/<int:pk>", methods=["POST"])
def tipo_persona_eliminar(pk):
    return _eliminar(TipoPersona, "id_tipo_persona", pk)


# ── TipoVehiculo ───────────────────────────────────────────────────────────────
@bp.route("/tipo-vehiculo/agregar", methods=["POST"])
def tipo_vehiculo_agregar():
    return _agregar(TipoVehiculo, {"nombre": request.form["nombre"].strip()})

@bp.route("/tipo-vehiculo/eliminar/<int:pk>", methods=["POST"])
def tipo_vehiculo_eliminar(pk):
    return _eliminar(TipoVehiculo, "id_tipo_vehiculo", pk)


# ── Uso ────────────────────────────────────────────────────────────────────────
@bp.route("/uso/agregar", methods=["POST"])
def uso_agregar():
    return _agregar(Uso, {
        "nombre":      request.form["nombre"].strip(),
        "descripcion": request.form.get("descripcion", "").strip() or None,
    })

@bp.route("/uso/eliminar/<int:pk>", methods=["POST"])
def uso_eliminar(pk):
    return _eliminar(Uso, "id_uso", pk)


# ── Marca ──────────────────────────────────────────────────────────────────────
@bp.route("/marca/agregar", methods=["POST"])
def marca_agregar():
    return _agregar(Marca, {"nombre": request.form["nombre"].strip()})

@bp.route("/marca/eliminar/<int:pk>", methods=["POST"])
def marca_eliminar(pk):
    return _eliminar(Marca, "id_marca", pk)


# ── Línea ──────────────────────────────────────────────────────────────────────
@bp.route("/linea/agregar", methods=["POST"])
def linea_agregar():
    return _agregar(Linea, {
        "nombre":      request.form["nombre"].strip(),
        "descripcion": request.form.get("descripcion", "").strip() or None,
        "id_marca_fk": int(request.form["id_marca_fk"]),
    })

@bp.route("/linea/eliminar/<int:pk>", methods=["POST"])
def linea_eliminar(pk):
    return _eliminar(Linea, "id_linea", pk)
