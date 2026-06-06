from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app.models import Persona, Negocio, Fotografia
from app import db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Página de inicio"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard principal"""
    # Contar registros activos del usuario actual
    personas_count = Persona.query.filter_by(usuario_id=current_user.id, activo=True).count()
    
    # Contar negocios del usuario (a través de personas)
    negocios_count = db.session.query(Negocio).join(Persona).filter(
        Persona.usuario_id == current_user.id,
        Negocio.activo == True
    ).count()
    
    # Contar fotografías del usuario
    fotografias_count = db.session.query(Fotografia).join(
        Persona, Fotografia.persona_id == Persona.id, isouter=True
    ).join(
        Negocio, Fotografia.negocio_id == Negocio.id, isouter=True
    ).filter(
        ((Persona.usuario_id == current_user.id) | 
         (Negocio.persona_propietaria.has(usuario_id=current_user.id))),
        Fotografia.activo == True
    ).count()
    
    return render_template('dashboard.html', 
                         personas_count=personas_count,
                         negocios_count=negocios_count,
                         fotografias_count=fotografias_count)
