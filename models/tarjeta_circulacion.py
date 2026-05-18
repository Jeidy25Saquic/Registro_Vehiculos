from datetime import date

from config.database import db


class TarjetaCirculacion(db.Model):
    __tablename__ = "tarjeta_circulacion"
    __table_args__ = {"schema": "vehiculos"}

    numero_tarjeta = db.Column(db.String, primary_key=True)
    fecha_registro = db.Column(db.Date, nullable=False, default=date.today)
    hora_registro = db.Column(db.Time)
    fecha_emision = db.Column(db.Date)
    fecha_validez = db.Column(db.Date)
    qr = db.Column(db.Text)
    placa_fk = db.Column(
        db.String, db.ForeignKey("vehiculos.vehiculo.placa"), nullable=False
    )
    nit_fk = db.Column(
        db.String, db.ForeignKey("vehiculos.propietario.nit"), nullable=False
    )
    estado = db.Column(db.Boolean, default=True)

    vehiculo = db.relationship("Vehiculo", back_populates="tarjetas")
    propietario = db.relationship("Propietario", back_populates="tarjetas")

    def to_dict(self):
        return {
            "numero_tarjeta": self.numero_tarjeta,
            "fecha_registro": str(self.fecha_registro),
            "hora_registro": str(self.hora_registro) if self.hora_registro else None,
            "fecha_emision": str(self.fecha_emision) if self.fecha_emision else None,
            "fecha_validez": str(self.fecha_validez) if self.fecha_validez else None,
            "qr": self.qr,
            "placa": self.placa_fk,
            "nit": self.nit_fk,
            "estado": self.estado,
            "propietario": self.propietario.nombre if self.propietario else None,
            "vehiculo": {
                "marca": self.vehiculo.linea.marca.nombre if self.vehiculo and self.vehiculo.linea and self.vehiculo.linea.marca else None,
                "linea": self.vehiculo.linea.nombre if self.vehiculo and self.vehiculo.linea else None,
                "color": self.vehiculo.color.nombre if self.vehiculo and self.vehiculo.color else None,
                "modelo": self.vehiculo.modelo if self.vehiculo else None,
            } if self.vehiculo else None,
        }
