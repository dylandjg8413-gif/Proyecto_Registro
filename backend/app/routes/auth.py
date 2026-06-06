from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import Usuario
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        nombre_usuario = request.form.get('nombre_usuario')
        password = request.form.get('password')
        
        usuario = Usuario.query.filter_by(nombre_usuario=nombre_usuario).first()
        
        if usuario and usuario.check_password(password) and usuario.activo:
            # Actualizar fecha de última sesión
            usuario.fecha_ultima_sesion = datetime.utcnow()
            db.session.commit()
            
            login_user(usuario, remember=request.form.get('recuerdame'))
            flash('¡Bienvenido!', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('Usuario o contraseña incorrectos, o usuario inactivo.', 'danger')
    
    return render_template('auth/login.html')

@auth_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    """Página de registro de nuevos usuarios"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        nombre_usuario = request.form.get('nombre_usuario')
        email = request.form.get('email')
        nombre_completo = request.form.get('nombre_completo')
        password = request.form.get('password')
        confirmar_password = request.form.get('confirmar_password')
        
        # Validaciones
        if not all([nombre_usuario, email, nombre_completo, password, confirmar_password]):
            flash('Todos los campos son requeridos.', 'danger')
            return render_template('auth/registro.html')
        
        if password != confirmar_password:
            flash('Las contraseñas no coinciden.', 'danger')
            return render_template('auth/registro.html')
        
        if len(password) < 6:
            flash('La contraseña debe tener al menos 6 caracteres.', 'danger')
            return render_template('auth/registro.html')
        
        # Verificar si el usuario ya existe
        if Usuario.query.filter_by(nombre_usuario=nombre_usuario).first():
            flash('El nombre de usuario ya existe.', 'danger')
            return render_template('auth/registro.html')
        
        if Usuario.query.filter_by(email=email).first():
            flash('El email ya está registrado.', 'danger')
            return render_template('auth/registro.html')
        
        # Crear nuevo usuario
        nuevo_usuario = Usuario(
            nombre_usuario=nombre_usuario,
            email=email,
            nombre_completo=nombre_completo
        )
        nuevo_usuario.set_password(password)
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash('¡Cuenta creada exitosamente! Por favor inicia sesión.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/registro.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """Cierra la sesión del usuario"""
    logout_user()
    flash('Sesión cerrada.', 'info')
    return redirect(url_for('auth.login'))
