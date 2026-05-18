"""Rutas para Vehículos y Propietarios."""

from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from config.database import db
from datetime import date
from models.vehiculo import Vehiculo
from models.propietario import Propietario
from  models.color import Color
from models.linea import Linea
from models.tipo_vehiculo import TipoVehiculo
from models.uso import Uso
from models.municipio import Municipio
from models.tipo_persona import TipoPersona
from models.marca import Marca

# ── Vehículos ──────────────────────────────────────────────────────────────────
veh_bp = Blueprint("vehiculos", __name__, url_prefix="/vehiculos")


@veh_bp.route("/")
def index():
    buscar = request.args.get("q", "").strip()
    query = Vehiculo.query
    if buscar:
        query = query.filter(
            db.or_(
                Vehiculo.placa.ilike(f"%{buscar}%"),
                Vehiculo.vin.ilike(f"%{buscar}%"),
            )
        )
    vehiculos = query.order_by(Vehiculo.placa).all()
    return render_template("vehiculos/index.html", vehiculos=vehiculos, buscar=buscar)


@veh_bp.route("/<placa>")
def detalle(placa):
    vehiculo = Vehiculo.query.get_or_404(placa)
    return render_template("vehiculos/detalle.html", vehiculo=vehiculo)


@veh_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        try:
            v = Vehiculo(
                placa=request.form["placa"].strip().upper(),
                vin=request.form["vin"].strip(),
                chasis=request.form.get("chasis", "").strip() or None,
                serie=request.form.get("serie", "").strip() or None,
                modelo=int(request.form["modelo"]) if request.form.get("modelo") else None,
                asientos=int(request.form["asientos"]) if request.form.get("asientos") else None,
                ejes=int(request.form["ejes"]) if request.form.get("ejes") else None,
                id_color_fk=int(request.form["id_color_fk"]),
                id_uso_fk=int(request.form["id_uso_fk"]),
                id_linea_fk=int(request.form["id_linea_fk"]),
                id_tipo_vehiculo_fk=int(request.form["id_tipo_vehiculo_fk"]),
            )
            db.session.add(v)
            db.session.commit()
            flash("Vehículo registrado exitosamente.", "success")
            return redirect(url_for("vehiculos.detalle", placa=v.placa))
        except Exception as e:
            db.session.rollback()
            flash(f"Error: {str(e)}", "danger")

    return render_template(
        "vehiculos/nuevo.html",
        colores=Color.query.order_by(Color.nombre).all(),
        usos=Uso.query.order_by(Uso.nombre).all(),
        lineas=Linea.query.join(Marca).order_by(Marca.nombre, Linea.nombre).all(),
        tipos=TipoVehiculo.query.order_by(TipoVehiculo.nombre).all(),
    )


# API JSON para vehículos
@veh_bp.route("/api/vehiculos")
def api_listar():
    return jsonify([v.to_dict() for v in Vehiculo.query.all()])


@veh_bp.route("/api/vehiculos/<placa>")
def api_detalle(placa):
    return jsonify(Vehiculo.query.get_or_404(placa).to_dict())


# ── Propietarios ───────────────────────────────────────────────────────────────
prop_bp = Blueprint("propietarios", __name__, url_prefix="/propietarios")


@prop_bp.route("/")
def index():
    buscar = request.args.get("q", "").strip()
    query = Propietario.query
    if buscar:
        query = query.filter(
            db.or_(
                Propietario.nit.ilike(f"%{buscar}%"),
                Propietario.nombre.ilike(f"%{buscar}%"),
                Propietario.cui.ilike(f"%{buscar}%"),
            )
        )
    propietarios = query.order_by(Propietario.nombre).all()
    return render_template("propietarios/index.html", propietarios=propietarios, buscar=buscar)


@prop_bp.route("/<nit>")
def detalle(nit):
    propietario = Propietario.query.get_or_404(nit)
    return render_template("propietarios/detalle.html", propietario=propietario)


@prop_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        try:
            nit = request.form["nit"].strip()
            tipo_id = int(request.form["id_tipo_persona_fk"])
            tipo = TipoPersona.query.get(tipo_id)
            es_natural = (tipo.nombre.lower() == "natural")  # o "persona individual"

            if es_natural:
                primer_apellido = request.form["primer_apellido"].strip()
                segundo_apellido = request.form.get("segundo_apellido", "").strip() or None
                apellido_casada = request.form.get("apellido_casada", "").strip() or None
                razon_social = None
                # Construir campo 'nombre' legacy: apellidos (sin nombres de pila, porque no tenemos)
                nombre_completo = f"{primer_apellido} {segundo_apellido or ''}".strip()
                if not nombre_completo:
                    nombre_completo = primer_apellido  # fallback
            else:
                razon_social = request.form["razon_social"].strip()
                primer_apellido = segundo_apellido = apellido_casada = None
                nombre_completo = razon_social

            p = Propietario(
                nit=nit,
                nombre=nombre_completo,
                primer_apellido=primer_apellido,
                segundo_apellido=segundo_apellido,
                apellido_casada=apellido_casada,
                razon_social=razon_social,
                cui=request.form.get("cui", "").strip() or None,
                direccion=request.form.get("direccion", "").strip() or None,
                id_municipio_fk=int(request.form["id_municipio_fk"]),
                id_tipo_persona_fk=tipo_id,
                fecha_registro=date.today(),
                telefono=request.form.get("telefono", "").strip() or None,
                email=request.form.get("email", "").strip() or None,
                fecha_nacimiento=request.form.get("fecha_nacimiento") or None,
            )
            db.session.add(p)
            db.session.commit()
            flash("Propietario registrado exitosamente.", "success")
            return redirect(url_for("propietarios.detalle", nit=p.nit))
        except Exception as e:
            db.session.rollback()
            flash(f"Error: {str(e)}", "danger")


    municipios = Municipio.query.options(db.joinedload(Municipio.departamento)).order_by(Municipio.nombre).all()
    tipos_persona = TipoPersona.query.order_by(TipoPersona.nombre).all()
    return render_template(
        "propietarios/nuevo.html",
        municipios=municipios,
        tipos_persona=tipos_persona,
    )


# API JSON para propietarios
@prop_bp.route("/api/propietarios")
def api_listar():
    return jsonify([p.to_dict() for p in Propietario.query.all()])


@prop_bp.route("/api/propietarios/<nit>")
def api_detalle(nit):
    return jsonify(Propietario.query.get_or_404(nit).to_dict())