from config.database import db


class Marca(db.Model):
    __tablename__ = "marca"
    __table_args__ = {"schema": "vehiculos"}

    id_marca = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)

    lineas = db.relationship("Linea", back_populates="marca")

    def to_dict(self):
        return {"id_marca": self.id_marca, "nombre": self.nombre}