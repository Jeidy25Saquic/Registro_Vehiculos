from config.database import db


class Linea(db.Model):
    __tablename__ = "linea"
    __table_args__ = {"schema": "vehiculos"}

    id_linea = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    descripcion = db.Column(db.Text)
    id_marca_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.marca.id_marca"), nullable=False)

    marca = db.relationship("Marca", back_populates="lineas")
    vehiculos = db.relationship("Vehiculo", back_populates="linea")

    def to_dict(self):
        return {
            "id_linea": self.id_linea,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "marca": self.marca.nombre if self.marca else None,
        }
