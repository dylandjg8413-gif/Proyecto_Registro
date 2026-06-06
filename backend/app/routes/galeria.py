from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app import db
from app.models import Fotografia, Persona, Negocio
from werkzeug.utils import secure_filename
from datetime import datetime
import os

galeria_bp = Blueprint('galeria', __name__, url_prefix='/galeria')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    """Verifica si el archivo tiene extensión permitida"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@galeria_bp.route('/')
@login_required
def galeria():
    """Ver galería de fotografías"""
    pagina = request.args.get('page', 1, type=int)
    filtro = request.args.get('filtro', 'todas')
    
    query = db.session.query(Fotografia).join(
        Persona, Fotografia.persona_id == Persona.id, isouter=True
    ).join(
        Negocio, Fotografia.negocio_id == Negocio.id, isouter=True
    ).filter(
        ((Persona.usuario_id == current_user.id) | (Negocio.persona_propietaria.has(usuario_id=current_user.id))) | Fotografia.persona_id.is_(None),
        Fotografia.activo == True
    )
    
    if filtro == 'personas':
        query = query.filter(Fotografia.tipo_fotografia == 'persona')
    elif filtro == 'negocios':
        query = query.filter(Fotografia.tipo_fotografia == 'negocio')
    
    fotografias = query.paginate(page=pagina, per_page=12)
    return render_template('galeria/galeria.html', fotografias=fotografias, filtro=filtro)

@galeria_bp.route('/subir-persona/<int:persona_id>', methods=['POST'])
@login_required
def subir_foto_persona(persona_id):
    """Subir fotografía de una persona"""
    persona = Persona.query.get_or_404(persona_id)
    
    if persona.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso.', 'danger')
        return redirect(url_for('galeria.galeria'))
    
    if 'archivo' not in request.files:
        flash('No se seleccionó archivo.', 'danger')
        return redirect(url_for('personas.ver_persona', persona_id=persona_id))
    
    archivo = request.files['archivo']
    
    if archivo.filename == '':
        flash('No se seleccionó archivo.', 'danger')
        return redirect(url_for('personas.ver_persona', persona_id=persona_id))
    
    if not allowed_file(archivo.filename):
        flash('Tipo de archivo no permitido.', 'danger')
        return redirect(url_for('personas.ver_persona', persona_id=persona_id))
    
    try:
        nombre_archivo = f"persona_{persona_id}_{datetime.utcnow().timestamp()}.{archivo.filename.rsplit('.', 1)[1].lower()}"
        ruta_archivo = os.path.join(current_app.config['UPLOAD_FOLDER'], nombre_archivo)
        
        archivo.save(ruta_archivo)
        
        fotografia = Fotografia(
            nombre_archivo=nombre_archivo,
            ruta_archivo=ruta_archivo,
            tipo_fotografia='persona',
            descripcion=request.form.get('descripcion'),
            persona_id=persona_id,
            tamaño_archivo=os.path.getsize(ruta_archivo)
        )
        
        db.session.add(fotografia)
        db.session.commit()
        
        flash('Fotografía subida exitosamente.', 'success')
    except Exception as e:
        flash(f'Error al subir fotografía: {str(e)}', 'danger')
    
    return redirect(url_for('personas.ver_persona', persona_id=persona_id))

@galeria_bp.route('/subir-negocio/<int:negocio_id>', methods=['POST'])
@login_required
def subir_foto_negocio(negocio_id):
    """Subir fotografía de un negocio"""
    negocio = Negocio.query.get_or_404(negocio_id)
    
    if negocio.persona_propietaria.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso.', 'danger')
        return redirect(url_for('galeria.galeria'))
    
    if 'archivo' not in request.files:
        flash('No se seleccionó archivo.', 'danger')
        return redirect(url_for('negocios.ver_negocio', negocio_id=negocio_id))
    
    archivo = request.files['archivo']
    
    if archivo.filename == '':
        flash('No se seleccionó archivo.', 'danger')
        return redirect(url_for('negocios.ver_negocio', negocio_id=negocio_id))
    
    if not allowed_file(archivo.filename):
        flash('Tipo de archivo no permitido.', 'danger')
        return redirect(url_for('negocios.ver_negocio', negocio_id=negocio_id))
    
    try:
        nombre_archivo = f"negocio_{negocio_id}_{datetime.utcnow().timestamp()}.{archivo.filename.rsplit('.', 1)[1].lower()}"
        ruta_archivo = os.path.join(current_app.config['UPLOAD_FOLDER'], nombre_archivo)
        
        archivo.save(ruta_archivo)
        
        fotografia = Fotografia(
            nombre_archivo=nombre_archivo,
            ruta_archivo=ruta_archivo,
            tipo_fotografia='negocio',
            descripcion=request.form.get('descripcion'),
            negocio_id=negocio_id,
            tamaño_archivo=os.path.getsize(ruta_archivo)
        )
        
        db.session.add(fotografia)
        db.session.commit()
        
        flash('Fotografía subida exitosamente.', 'success')
    except Exception as e:
        flash(f'Error al subir fotografía: {str(e)}', 'danger')
    
    return redirect(url_for('negocios.ver_negocio', negocio_id=negocio_id))

@galeria_bp.route('/foto/<int:foto_id>/eliminar', methods=['POST'])
@login_required
def eliminar_foto(foto_id):
    """Eliminar una fotografía"""
    fotografia = Fotografia.query.get_or_404(foto_id)
    
    # Verificar permisos
    if fotografia.persona and fotografia.persona.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso.', 'danger')
    elif fotografia.negocio and fotografia.negocio.persona_propietaria.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso.', 'danger')
    else:
        try:
            fotografia.eliminar_archivo()
            fotografia.activo = False
            db.session.commit()
            flash('Fotografía eliminada exitosamente.', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al eliminar fotografía: {str(e)}', 'danger')
    
    return redirect(url_for('galeria.galeria'))
