
from config.database import db


class HistorialPropietario(db.Model):
    __tablename__ = "historial_propietario"
    __table_args__ = {"schema": "vehiculos"}
    id_historial = db.Column(db.Integer, primary_key=True)
    placa_fk = db.Column(db.String, db.ForeignKey("vehiculos.vehiculo.placa"))
    nit_anterior_fk = db.Column(db.String, db.ForeignKey("vehiculos.propietario.nit"))
    nit_nuevo_fk = db.Column(db.String, db.ForeignKey("vehiculos.propietario.nit"))
    fecha_cambio = db.Column(db.Date)
    motivo = db.Column(db.String)
    numero_tarjeta_fk = db.Column(db.String, db.ForeignKey("vehiculos.tarjeta_circulacion.numero_tarjeta"))


class HistorialMotor(db.Model):
    __tablename__ = "historial_motor"
    __table_args__ = {"schema": "vehiculos"}
    id_historial = db.Column(db.Integer, primary_key=True)
    placa_fk = db.Column(db.String, db.ForeignKey("vehiculos.vehiculo.placa"))
    motor_anterior_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.motor.id_motor"))
    motor_nuevo_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.motor.id_motor"))
    fecha_cambio = db.Column(db.Date)
    numero_tarjeta_fk = db.Column(db.String, db.ForeignKey("vehiculos.tarjeta_circulacion.numero_tarjeta"))


class HistorialColor(db.Model):
    __tablename__ = "historial_color"
    __table_args__ = {"schema": "vehiculos"}
    id_historial = db.Column(db.Integer, primary_key=True)
    placa_fk = db.Column(db.String, db.ForeignKey("vehiculos.vehiculo.placa"))
    color_anterior_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.color.id_color"))
    color_nuevo_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.color.id_color"))
    fecha_cambio = db.Column(db.Date)
    numero_tarjeta_fk = db.Column(db.String, db.ForeignKey("vehiculos.tarjeta_circulacion.numero_tarjeta"))


# Modelo PagoImpuesto (si lo agregaste; si no, lo creamos)
class PagoImpuesto(db.Model):
    __tablename__ = "pago_impuesto"
    __table_args__ = {"schema": "vehiculos"}
    id_pago = db.Column(db.Integer, primary_key=True)
    numero_tarjeta_fk = db.Column(db.String, db.ForeignKey("vehiculos.tarjeta_circulacion.numero_tarjeta"))
    anio = db.Column(db.Integer)
    fecha_pago = db.Column(db.Date)
    monto = db.Column(db.Numeric(10,2))
    recibo = db.Column(db.String(50))