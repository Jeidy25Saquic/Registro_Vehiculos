"""
Rutas para Tarjetas de Circulación.
Cubre: consulta, generación, mantenimiento, desactivación.
"""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from config.database import db

from models.tarjeta_circulacion import TarjetaCirculacion
from models.vehiculo import Vehiculo
from models.propietario import Propietario
from models.motor import Motor
from models.color import Color


from datetime import date, datetime, timedelta
import uuid

bp = Blueprint("tarjetas", __name__, url_prefix="/tarjetas")


# ─── VISTA PRINCIPAL ───────────────────────────────────────────────────────────

@bp.route("/")
def index():
    """Lista todas las tarjetas con filtros."""
    estado = request.args.get("estado", "all")
    buscar = request.args.get("q", "").strip()

    query = TarjetaCirculacion.query

    if estado == "activa":
        query = query.filter_by(estado=True)
    elif estado == "inactiva":
        query = query.filter_by(estado=False)

    if buscar:
        query = query.filter(
            db.or_(
                TarjetaCirculacion.numero_tarjeta.ilike(f"%{buscar}%"),
                TarjetaCirculacion.placa_fk.ilike(f"%{buscar}%"),
                TarjetaCirculacion.nit_fk.ilike(f"%{buscar}%"),
            )
        )

    tarjetas = query.order_by(TarjetaCirculacion.fecha_registro.desc()).all()
    return render_template(
        "tarjetas/index.html",
        tarjetas=tarjetas,
        estado_filtro=estado,
        buscar=buscar,
    )


# ─── DETALLE ───────────────────────────────────────────────────────────────────

@bp.route("/<numero>")
def detalle(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    return render_template("tarjetas/detalle.html", tarjeta=tarjeta)


# ─── NUEVA TARJETA ─────────────────────────────────────────────────────────────

@bp.route("/nueva", methods=["GET", "POST"])
def nueva():
    if request.method == "POST":
        try:
            numero = request.form["numero_tarjeta"].strip()
            placa = request.form["placa_fk"].strip().upper()
            nit = request.form["nit_fk"].strip()
            fecha_emision = date.fromisoformat(request.form["fecha_emision"])
            dias_validez = int(request.form.get("dias_validez", 365))
            fecha_validez = fecha_emision + timedelta(days=dias_validez)

            # Verificar que no exista
            if TarjetaCirculacion.query.get(numero):
                flash("Ya existe una tarjeta con ese número.", "danger")
                return redirect(url_for("tarjetas.nueva"))

            # Verificar que el vehículo exista
            if not Vehiculo.query.get(placa):
                flash(f"No se encontró el vehículo con placa {placa}.", "danger")
                return redirect(url_for("tarjetas.nueva"))

            # Verificar que el propietario exista
            if not Propietario.query.get(nit):
                flash(f"No se encontró el propietario con NIT {nit}.", "danger")
                return redirect(url_for("tarjetas.nueva"))

            tarjeta = TarjetaCirculacion(
                numero_tarjeta=numero,
                placa_fk=placa,
                nit_fk=nit,
                fecha_registro=date.today(),
                hora_registro=datetime.now().time(),
                fecha_emision=fecha_emision,
                fecha_validez=fecha_validez,
                qr=f"GT-TC-{numero}",
                estado=True,
            )
            db.session.add(tarjeta)
            db.session.commit()
            flash("Tarjeta de circulación generada exitosamente.", "success")
            return redirect(url_for("tarjetas.detalle", numero=numero))

        except Exception as e:
            db.session.rollback()
            flash(f"Error al crear la tarjeta: {str(e)}", "danger")

    propietarios = Propietario.query.order_by(Propietario.nombre).all()
    vehiculos = Vehiculo.query.order_by(Vehiculo.placa).all()
    return render_template("tarjetas/nueva.html", propietarios=propietarios, vehiculos=vehiculos)


# ─── CAMBIO DE DUEÑO ──────────────────────────────────────────────────────────

@bp.route("/<numero>/cambio-dueno", methods=["GET", "POST"])
def cambio_dueno(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)

    if request.method == "POST":
        nuevo_nit = request.form["nit_nuevo"].strip()
        propietario = Propietario.query.get(nuevo_nit)
        if not propietario:
            flash("Propietario no encontrado.", "danger")
            return redirect(url_for("tarjetas.cambio_dueno", numero=numero))
        tarjeta.nit_fk = nuevo_nit
        db.session.commit()
        flash(f"Propietario actualizado a {propietario.nombre}.", "success")
        return redirect(url_for("tarjetas.detalle", numero=numero))

    propietarios = Propietario.query.order_by(Propietario.nombre).all()
    return render_template("tarjetas/cambio_dueno.html", tarjeta=tarjeta, propietarios=propietarios)


# ─── CAMBIO DE COLOR ──────────────────────────────────────────────────────────

@bp.route("/<numero>/cambio-color", methods=["GET", "POST"])
def cambio_color(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    vehiculo = tarjeta.vehiculo

    if request.method == "POST":
        nuevo_color_id = int(request.form["id_color"])
        color = Color.query.get(nuevo_color_id)
        if not color:
            flash("Color no válido.", "danger")
            return redirect(url_for("tarjetas.cambio_color", numero=numero))
        vehiculo.id_color_fk = nuevo_color_id
        db.session.commit()
        flash(f"Color actualizado a {color.nombre}.", "success")
        return redirect(url_for("tarjetas.detalle", numero=numero))

    colores = Color.query.order_by(Color.nombre).all()
    return render_template("tarjetas/cambio_color.html", tarjeta=tarjeta, colores=colores)


# ─── CAMBIO DE MOTOR ──────────────────────────────────────────────────────────

@bp.route("/<numero>/cambio-motor", methods=["GET", "POST"])
def cambio_motor(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    motor = tarjeta.vehiculo.motor if tarjeta.vehiculo else None

    if request.method == "POST":
        cilindros = int(request.form["cilindros"])
        cc = int(request.form["cc"])
        if motor:
            motor.cilindros = cilindros
            motor.cc = cc
        else:
            nuevo_motor = Motor(
                cilindros=cilindros,
                cc=cc,
                placa_fk=tarjeta.placa_fk,
            )
            db.session.add(nuevo_motor)
        db.session.commit()
        flash("Datos de motor actualizados correctamente.", "success")
        return redirect(url_for("tarjetas.detalle", numero=numero))

    return render_template("tarjetas/cambio_motor.html", tarjeta=tarjeta, motor=motor)


# ─── DESACTIVAR TARJETA ───────────────────────────────────────────────────────

@bp.route("/<numero>/desactivar", methods=["POST"])
def desactivar(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    motivo = request.form.get("motivo", "manual")
    tarjeta.estado = False
    db.session.commit()
    flash(f"Tarjeta {numero} desactivada por: {motivo}.", "warning")
    return redirect(url_for("tarjetas.detalle", numero=numero))


# ─── REACTIVAR TARJETA ────────────────────────────────────────────────────────

@bp.route("/<numero>/reactivar", methods=["POST"])
def reactivar(numero):
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    tarjeta.estado = True
    db.session.commit()
    flash(f"Tarjeta {numero} reactivada exitosamente.", "success")
    return redirect(url_for("tarjetas.detalle", numero=numero))


# ════════════════════════════════════════════════════════════════════
#  API JSON  (para Postman)
# ════════════════════════════════════════════════════════════════════

@bp.route("/api/tarjetas", methods=["GET"])
def api_listar():
    """GET /tarjetas/api/tarjetas — Lista todas las tarjetas."""
    tarjetas = TarjetaCirculacion.query.all()
    return jsonify([t.to_dict() for t in tarjetas])


@bp.route("/api/tarjetas/<numero>", methods=["GET"])
def api_detalle(numero):
    """GET /tarjetas/api/tarjetas/<numero> — Detalle de una tarjeta."""
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    return jsonify(tarjeta.to_dict())


@bp.route("/api/tarjetas", methods=["POST"])
def api_crear():
    """POST /tarjetas/api/tarjetas — Crear nueva tarjeta (JSON body)."""
    data = request.get_json()
    try:
        dias = data.get("dias_validez", 365)
        fecha_emision = date.fromisoformat(data["fecha_emision"])
        tarjeta = TarjetaCirculacion(
            numero_tarjeta=data["numero_tarjeta"],
            placa_fk=data["placa_fk"].upper(),
            nit_fk=data["nit_fk"],
            fecha_registro=date.today(),
            hora_registro=datetime.now().time(),
            fecha_emision=fecha_emision,
            fecha_validez=fecha_emision + timedelta(days=dias),
            qr=f"GT-TC-{data['numero_tarjeta']}",
            estado=True,
        )
        db.session.add(tarjeta)
        db.session.commit()
        return jsonify(tarjeta.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@bp.route("/api/tarjetas/<numero>/estado", methods=["PATCH"])
def api_cambiar_estado(numero):
    """PATCH /tarjetas/api/tarjetas/<numero>/estado — Activar o desactivar."""
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    data = request.get_json()
    tarjeta.estado = data.get("estado", tarjeta.estado)
    db.session.commit()
    return jsonify(tarjeta.to_dict())


@bp.route("/api/tarjetas/<numero>/dueno", methods=["PATCH"])
def api_cambio_dueno(numero):
    """PATCH /tarjetas/api/tarjetas/<numero>/dueno — Cambiar propietario."""
    tarjeta = TarjetaCirculacion.query.get_or_404(numero)
    data = request.get_json()
    nit = data.get("nit_fk")
    if not Propietario.query.get(nit):
        return jsonify({"error": "Propietario no encontrado"}), 404
    tarjeta.nit_fk = nit
    db.session.commit()
    return jsonify(tarjeta.to_dict())
