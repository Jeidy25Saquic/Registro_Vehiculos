from config.database import db
from datetime import date

class Propietario(db.Model):
    __tablename__ = "propietario"
    __table_args__ = {"schema": "vehiculos"}

    nit = db.Column(db.String, primary_key=True)
    # Solo los campos que existen en la BD
    primer_apellido = db.Column(db.String(50))
    segundo_apellido = db.Column(db.String(50))
    apellido_casada = db.Column(db.String(50))
    razon_social = db.Column(db.String(200))
    fecha_nacimiento = db.Column(db.Date)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    nombre = db.Column(db.String, nullable=False)          # campo legacy
    cui = db.Column(db.String)
    direccion = db.Column(db.String)
    id_tipo_persona_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.tipo_persona.id_tipo_persona"), nullable=False)
    fecha_registro = db.Column(db.Date, nullable=False, default=date.today)
    id_municipio_fk = db.Column(db.Integer, db.ForeignKey("vehiculos.municipio.id_municipio"), nullable=False)

    # Relaciones
    tipo_persona = db.relationship("TipoPersona", back_populates="propietarios")
    municipio = db.relationship("Municipio", back_populates="propietarios")
    tarjetas = db.relationship("TarjetaCirculacion", back_populates="propietario")
    # Las siguientes relaciones están comentadas porque no se usan actualmente
    # vehiculos_propietario = db.relationship("VehiculoPropietario", back_populates="propietario")
    # historial_propietario_anterior = db.relationship("HistorialPropietario", foreign_keys="HistorialPropietario.nit_anterior_fk")
    # historial_propietario_nuevo = db.relationship("HistorialPropietario", foreign_keys="HistorialPropietario.nit_nuevo_fk")

    @property
    def nombre_completo(self):
        """Devuelve el nombre completo para personas naturales (si aplica)."""
        if self.razon_social:
            return self.razon_social
        # Construir con apellidos (formato "Apellido1 Apellido2")
        partes = [self.primer_apellido, self.segundo_apellido]
        return ' '.join(p for p in partes if p) or self.nombre

    @property
    def departamento(self):
        """Para compatibilidad con plantillas que esperan propietario.departamento.nombre."""
        if self.municipio:
            return self.municipio.departamento
        return None

    def to_dict(self):
        return {
            "nit": self.nit,
            "nombre": self.nombre_completo,
            "cui": self.cui,
            "direccion": self.direccion,
            "departamento": self.departamento.nombre if self.departamento else None,
            "tipo_persona": self.tipo_persona.nombre if self.tipo_persona else None,
            "fecha_registro": str(self.fecha_registro),
            "primer_apellido": self.primer_apellido,
            "segundo_apellido": self.segundo_apellido,
            "razon_social": self.razon_social,
            "telefono": self.telefono,
            "email": self.email,
        }