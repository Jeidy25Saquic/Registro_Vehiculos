"""
app.py — Punto de entrada del sistema de tarjetas de circulación vehicular.
Universidad Rafael Landívar — Bases de Datos I — Fase II
"""

import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "dev-key-change-in-prod")

    # ── Base de datos ──────────────────────────────────────────────────────────
    from config.database import init_app
    init_app(app)

    # ── Blueprints ─────────────────────────────────────────────────────────────
    from routes import tarjetas_bp, veh_bp, prop_bp, catalogos_bp
    app.register_blueprint(tarjetas_bp)
    app.register_blueprint(veh_bp)
    app.register_blueprint(prop_bp)
    app.register_blueprint(catalogos_bp)

    # ── Ruta principal ─────────────────────────────────────────────────────────
    @app.route("/")
    def index():

        from models.tarjeta_circulacion import TarjetaCirculacion
        from models.vehiculo import Vehiculo
        from models.propietario import Propietario
        stats = {
            "total_tarjetas": TarjetaCirculacion.query.count(),
            "tarjetas_activas": TarjetaCirculacion.query.filter_by(estado=True).count(),
            "tarjetas_inactivas": TarjetaCirculacion.query.filter_by(estado=False).count(),
            "total_vehiculos": Vehiculo.query.count(),
            "total_propietarios": Propietario.query.count(),
        }
        recientes = (
            TarjetaCirculacion.query
            .filter_by(estado=True)
            .order_by(TarjetaCirculacion.fecha_registro.desc())
            .limit(5)
            .all()
        )
        return render_template("index.html", stats=stats, recientes=recientes)

    # ── API Health check ───────────────────────────────────────────────────────
    @app.route("/api/health")
    def health():
        return jsonify({"status": "ok", "sistema": "Tarjetas de Circulación GT"})

    # ── Manejadores de error ───────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("500.html"), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "True") == "True", port=5000)
