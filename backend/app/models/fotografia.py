from app import db
from datetime import datetime
import os

class Fotografia(db.Model):
    """Modelo para almacenar referencias a fotografías"""
    __tablename__ = 'fotografias'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre_archivo = db.Column(db.String(255), nullable=False)
    ruta_archivo = db.Column(db.String(500), nullable=False)
    tipo_fotografia = db.Column(db.String(50), nullable=False)  # persona, negocio
    descripcion = db.Column(db.Text)
    
    # Relaciones polimórficas
    persona_id = db.Column(db.Integer, db.ForeignKey('personas.id'))
    negocio_id = db.Column(db.Integer, db.ForeignKey('negocios.id'))
    
    # Control del registro
    fecha_captura = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_carga = db.Column(db.DateTime, default=datetime.utcnow)
    tamaño_archivo = db.Column(db.Integer)  # en bytes
    activo = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<Fotografia {self.nombre_archivo}>'
    
    def eliminar_archivo(self):
        """Elimina el archivo del sistema si existe"""
        try:
            if os.path.exists(self.ruta_archivo):
                os.remove(self.ruta_archivo)
                return True
        except Exception as e:
            print(f"Error al eliminar archivo: {e}")
        return False
