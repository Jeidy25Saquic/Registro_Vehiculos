from config.database import db

class Departamento(db.Model):
    __tablename__ = "departamento"
    __table_args__ = {"schema": "vehiculos"}

    id_departamento = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False, unique=True)

    #propietarios = db.relationship("Propietario", back_populates="departamento")
    municipios = db.relationship("Municipio", back_populates="departamento")

    def to_dict(self):
        return {"id_departamento": self.id_departamento, "nombre": self.nombre}