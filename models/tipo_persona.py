from config.database import db


class TipoPersona(db.Model):
    __tablename__ = "tipo_persona"
    __table_args__ = {"schema": "vehiculos"}

    id_tipo_persona = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)

    propietarios = db.relationship("Propietario", back_populates="tipo_persona")

    def to_dict(self):
        return {"id_tipo_persona": self.id_tipo_persona, "nombre": self.nombre}