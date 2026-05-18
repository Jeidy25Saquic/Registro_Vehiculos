from config.database import db
class Color(db.Model):
    __tablename__ = "color"
    __table_args__ = {"schema": "vehiculos"}

    id_color = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)

    # Relación inversa
    vehiculos = db.relationship("Vehiculo", back_populates="color")

    def to_dict(self):
        return {"id_color": self.id_color, "nombre": self.nombre}
