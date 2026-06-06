from app import db
from datetime import datetime

class Persona(db.Model):
    """Modelo para registrar personas"""
    __tablename__ = 'personas'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, index=True)
    apellido = db.Column(db.String(100), nullable=False, index=True)
    numero_identificacion = db.Column(db.String(50), unique=True, nullable=False, index=True)
    tipo_identificacion = db.Column(db.String(20), nullable=False)  # Cédula, Pasaporte, etc.
    email = db.Column(db.String(120), index=True)
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.Text)
    ciudad = db.Column(db.String(100))
    departamento = db.Column(db.String(100))
    pais = db.Column(db.String(100), default='Colombia')
    fecha_nacimiento = db.Column(db.Date)
    genero = db.Column(db.String(20))
    observaciones = db.Column(db.Text)
    
    # Control del registro
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)
    
    # Relaciones
    negocios = db.relationship('Negocio', backref='persona_propietaria', lazy=True, cascade='all, delete-orphan')
    fotografias = db.relationship('Fotografia', backref='persona', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Persona {self.nombre} {self.apellido}>'
    
    def nombre_completo(self):
        return f'{self.nombre} {self.apellido}'
