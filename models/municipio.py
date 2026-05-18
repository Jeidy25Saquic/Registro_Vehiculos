from config.database import db


class Municipio(db.Model):
    __tablename__ = "municipio"
    __table_args__ = {"schema": "vehiculos"}
    id_municipio = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    id_departamento_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.departamento.id_departamento"), nullable=False)
    departamento = db.relationship("Departamento", back_populates="municipios")
    propietarios = db.relationship("Propietario", back_populates="municipio")