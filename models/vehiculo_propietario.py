from datetime import date
from config.database import db

class VehiculoPropietario(db.Model):
    __tablename__ = "vehiculo_propietario"
    __table_args__ = {"schema": "vehiculos"}
    placa_fk = db.Column(db.String, db.ForeignKey("vehiculos.vehiculo.placa"), primary_key=True)
    nit_fk = db.Column(db.String, db.ForeignKey("vehiculos.propietario.nit"), primary_key=True)
    fecha_inicio = db.Column(db.Date, primary_key=True, default=date.today)
    porcentaje_participacion = db.Column(db.Numeric(5,2))
    representante_comun = db.Column(db.Boolean, default=False)
    fecha_fin = db.Column(db.Date)
    # Las siguientes relaciones se comentan porque no existen back_populates en Vehiculo ni Propietario
    # vehiculo = db.relationship("Vehiculo", back_populates="copropietarios")
    # propietario = db.relationship("Propietario", back_populates="vehiculos_propietario")