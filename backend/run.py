#!/usr/bin/env python3
"""
Punto de entrada de la aplicación
"""
import os
from app import create_app, db

# Crear aplicación
app = create_app(os.environ.get('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Contexto para flask shell"""
    from app.models import Usuario, Persona, Negocio, Fotografia
    return {
        'db': db,
        'Usuario': Usuario,
        'Persona': Persona,
        'Negocio': Negocio,
        'Fotografia': Fotografia
    }

@app.cli.command()
def init_db():
    """Inicializar base de datos"""
    db.create_all()
    print('Base de datos inicializada.')

@app.cli.command()
def create_admin():
    """Crear usuario administrador"""
    from app.models import Usuario
    
    nombre_usuario = input('Nombre de usuario: ')
    email = input('Email: ')
    nombre_completo = input('Nombre completo: ')
    password = input('Contraseña: ')
    
    if Usuario.query.filter_by(nombre_usuario=nombre_usuario).first():
        print('El usuario ya existe.')
        return
    
    admin = Usuario(
        nombre_usuario=nombre_usuario,
        email=email,
        nombre_completo=nombre_completo,
        es_administrador=True
    )
    admin.set_password(password)
    
    db.session.add(admin)
    db.session.commit()
    
    print(f'Administrador {nombre_usuario} creado exitosamente.')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
