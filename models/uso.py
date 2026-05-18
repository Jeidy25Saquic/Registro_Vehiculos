from config.database import db


class Uso(db.Model):
    __tablename__ = "uso"
    __table_args__ = {"schema": "vehiculos"}

    id_uso = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)
    descripcion = db.Column(db.Text)

    vehiculos = db.relationship("Vehiculo", back_populates="uso")

    def to_dict(self):
        return {
            "id_uso": self.id_uso,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
        }