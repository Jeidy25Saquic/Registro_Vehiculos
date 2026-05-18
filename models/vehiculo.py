from config.database import db


class Vehiculo(db.Model):
    __tablename__ = "vehiculo"
    __table_args__ = {"schema": "vehiculos"}

    placa = db.Column(db.String, primary_key=True)
    vin = db.Column(db.String, nullable=False, unique=True)
    chasis = db.Column(db.String)
    serie = db.Column(db.String)
    modelo = db.Column(db.Integer)
    asientos = db.Column(db.Integer)
    ejes = db.Column(db.Integer)
    id_color_fk = db.Column(
        db.Integer, db.ForeignKey("vehiculos.color.id_color"), nullable=False
    )
    id_uso_fk = db.Column(
        db.Integer, db.ForeignKey("vehiculos.uso.id_uso"), nullable=False
    )
    id_linea_fk = db.Column(
        db.Integer, db.ForeignKey("vehiculos.linea.id_linea"), nullable=False
    )
    id_tipo_vehiculo_fk = db.Column(
        db.Integer,
        db.ForeignKey("vehiculos.tipo_vehiculo.id_tipo_vehiculo"),
        nullable=False,
    )

    color = db.relationship("Color", back_populates="vehiculos")
    uso = db.relationship("Uso", back_populates="vehiculos")
    linea = db.relationship("Linea", back_populates="vehiculos")
    tipo_vehiculo = db.relationship("TipoVehiculo", back_populates="vehiculos")
    motor = db.relationship("Motor", back_populates="vehiculo", uselist=False)
    tarjetas = db.relationship("TarjetaCirculacion", back_populates="vehiculo")

    def to_dict(self):
        return {
            "placa": self.placa,
            "vin": self.vin,
            "chasis": self.chasis,
            "serie": self.serie,
            "modelo": self.modelo,
            "asientos": self.asientos,
            "ejes": self.ejes,
            "color": self.color.nombre if self.color else None,
            "uso": self.uso.nombre if self.uso else None,
            "linea": self.linea.nombre if self.linea else None,
            "marca": self.linea.marca.nombre if self.linea and self.linea.marca else None,
            "tipo_vehiculo": self.tipo_vehiculo.nombre if self.tipo_vehiculo else None,
            "motor": self.motor.to_dict() if self.motor else None,
        }
