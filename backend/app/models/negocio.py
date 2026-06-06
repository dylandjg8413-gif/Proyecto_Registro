from app import db
from datetime import datetime

class Negocio(db.Model):
    """Modelo para registrar negocios"""
    __tablename__ = 'negocios'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False, index=True)
    descripcion = db.Column(db.Text)
    tipo_actividad = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.Text, nullable=False)
    ciudad = db.Column(db.String(100))
    departamento = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(120))
    sitio_web = db.Column(db.String(200))
    numero_registro = db.Column(db.String(100), unique=True, index=True)
    
    # Relación con persona propietaria
    persona_id = db.Column(db.Integer, db.ForeignKey('personas.id'), nullable=False)
    
    # Control del registro
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    observaciones = db.Column(db.Text)
    activo = db.Column(db.Boolean, default=True)
    
    # Relaciones
    fotografias = db.relationship('Fotografia', backref='negocio', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Negocio {self.nombre}>'
