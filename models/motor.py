from config.database import db


class Motor(db.Model):
    __tablename__ = "motor"
    __table_args__ = {"schema": "vehiculos"}

    id_motor = db.Column(db.Integer, primary_key=True)
    cilindros = db.Column(db.Integer)
    cc = db.Column(db.Integer)
    placa_fk = db.Column(
        db.String,
        db.ForeignKey("vehiculos.vehiculo.placa"),
        nullable=False,
        unique=True,
    )
    numero_motor = db.Column(db.String(50), nullable=False, unique=True)  # ← AGREGAR

    vehiculo = db.relationship("Vehiculo", back_populates="motor")

    def to_dict(self):
        return {
            "id_motor": self.id_motor,
            "cilindros": self.cilindros,
            "cc": self.cc,
            "placa": self.placa_fk,
            "numero_motor": self.numero_motor,   
        }