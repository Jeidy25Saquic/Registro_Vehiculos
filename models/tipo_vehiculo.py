from config.database import db


class TipoVehiculo(db.Model):
    __tablename__ = "tipo_vehiculo"
    __table_args__ = {"schema": "vehiculos"}

    id_tipo_vehiculo = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)

    vehiculos = db.relationship("Vehiculo", back_populates="tipo_vehiculo")

    def to_dict(self):
        return {"id_tipo_vehiculo": self.id_tipo_vehiculo, "nombre": self.nombre}