from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import Usuario, Persona, Negocio, Fotografia
from datetime import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_requerido(f):
    """Decorador para requerir rol de administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.es_administrador:
            flash('Acceso denegado. Solo administradores pueden acceder.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_requerido
def panel_admin():
    """Panel administrativo principal"""
    total_usuarios = Usuario.query.count()
    total_personas = Persona.query.count()
    total_negocios = Negocio.query.count()
    total_fotografias = Fotografia.query.count()
    
    usuarios_recientes = Usuario.query.order_by(Usuario.fecha_creacion.desc()).limit(5).all()
    
    return render_template('admin/panel.html',
                         total_usuarios=total_usuarios,
                         total_personas=total_personas,
                         total_negocios=total_negocios,
                         total_fotografias=total_fotografias,
                         usuarios_recientes=usuarios_recientes)

@admin_bp.route('/usuarios')
@login_required
@admin_requerido
def listar_usuarios():
    """Listar todos los usuarios"""
    pagina = request.args.get('page', 1, type=int)
    usuarios = Usuario.query.paginate(page=pagina, per_page=10)
    return render_template('admin/usuarios.html', usuarios=usuarios)

@admin_bp.route('/usuarios/<int:usuario_id>/editar-rol', methods=['POST'])
@login_required
@admin_requerido
def editar_rol_usuario(usuario_id):
    """Cambiar rol de un usuario"""
    if usuario_id == current_user.id:
        flash('No puedes cambiar tu propio rol.', 'danger')
        return redirect(url_for('admin.listar_usuarios'))
    
    usuario = Usuario.query.get_or_404(usuario_id)
    
    try:
        usuario.es_administrador = not usuario.es_administrador
        db.session.commit()
        
        rol = 'Administrador' if usuario.es_administrador else 'Usuario'
        flash(f'Rol de {usuario.nombre_usuario} cambiado a {rol}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al cambiar rol: {str(e)}', 'danger')
    
    return redirect(url_for('admin.listar_usuarios'))

@admin_bp.route('/usuarios/<int:usuario_id>/toggle-activo', methods=['POST'])
@login_required
@admin_requerido
def toggle_usuario_activo(usuario_id):
    """Activar o desactivar un usuario"""
    if usuario_id == current_user.id:
        flash('No puedes desactivar tu propia cuenta.', 'danger')
        return redirect(url_for('admin.listar_usuarios'))
    
    usuario = Usuario.query.get_or_404(usuario_id)
    
    try:
        usuario.activo = not usuario.activo
        db.session.commit()
        
        estado = 'activado' if usuario.activo else 'desactivado'
        flash(f'Usuario {usuario.nombre_usuario} {estado}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error: {str(e)}', 'danger')
    
    return redirect(url_for('admin.listar_usuarios'))

@admin_bp.route('/estadisticas')
@login_required
@admin_requerido
def estadisticas():
    """Ver estadísticas del sistema"""
    total_usuarios = Usuario.query.count()
    usuarios_activos = Usuario.query.filter_by(activo=True).count()
    usuarios_administradores = Usuario.query.filter_by(es_administrador=True).count()
    
    total_personas = Persona.query.count()
    personas_activas = Persona.query.filter_by(activo=True).count()
    
    total_negocios = Negocio.query.count()
    negocios_activos = Negocio.query.filter_by(activo=True).count()
    
    total_fotografias = Fotografia.query.count()
    fotografias_personas = Fotografia.query.filter_by(tipo_fotografia='persona').count()
    fotografias_negocios = Fotografia.query.filter_by(tipo_fotografia='negocio').count()
    
    return render_template('admin/estadisticas.html',
                         total_usuarios=total_usuarios,
                         usuarios_activos=usuarios_activos,
                         usuarios_administradores=usuarios_administradores,
                         total_personas=total_personas,
                         personas_activas=personas_activas,
                         total_negocios=total_negocios,
                         negocios_activos=negocios_activos,
                         total_fotografias=total_fotografias,
                         fotografias_personas=fotografias_personas,
                         fotografias_negocios=fotografias_negocios)

@admin_bp.route('/reportes')
@login_required
@admin_requerido
def reportes():
    """Ver reportes del sistema"""
    usuarios_por_actividad = db.session.query(
        Usuario.nombre_usuario,
        db.func.count(Persona.id).label('personas_registradas')
    ).outerjoin(Persona).group_by(Usuario.id).all()
    
    negocios_por_tipo = db.session.query(
        Negocio.tipo_actividad,
        db.func.count(Negocio.id).label('cantidad')
    ).filter(Negocio.activo == True).group_by(Negocio.tipo_actividad).all()
    
    return render_template('admin/reportes.html',
                         usuarios_por_actividad=usuarios_por_actividad,
                         negocios_por_tipo=negocios_por_tipo)
