from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Negocio, Persona, Fotografia
from datetime import datetime

negocios_bp = Blueprint('negocios', __name__, url_prefix='/negocios')

@negocios_bp.route('/')
@login_required
def listar_negocios():
    """Listar todos los negocios"""
    pagina = request.args.get('page', 1, type=int)
    negocios = db.session.query(Negocio).join(Persona).filter(
        Persona.usuario_id == current_user.id,
        Negocio.activo == True
    ).paginate(page=pagina, per_page=10)
    return render_template('negocios/listar.html', negocios=negocios)

@negocios_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
def registrar_negocio():
    """Registrar un nuevo negocio"""
    personas = Persona.query.filter_by(usuario_id=current_user.id, activo=True).all()
    
    if request.method == 'POST':
        try:
            # Generar numero_registro automáticamente si está vacío
            numero_registro = request.form.get('numero_registro')
            if not numero_registro or numero_registro.strip() == '':
                # Generar basado en persona_id y timestamp
                import uuid
                numero_registro = f"NEG-{request.form.get('persona_id')}-{uuid.uuid4().hex[:8].upper()}"
            
            negocio = Negocio(
                nombre=request.form.get('nombre'),
                descripcion=request.form.get('descripcion'),
                tipo_actividad=request.form.get('tipo_actividad'),
                direccion=request.form.get('direccion'),
                ciudad=request.form.get('ciudad'),
                departamento=request.form.get('departamento'),
                telefono=request.form.get('telefono'),
                email=request.form.get('email'),
                sitio_web=request.form.get('sitio_web'),
                numero_registro=numero_registro,
                observaciones=request.form.get('observaciones'),
                persona_id=request.form.get('persona_id')
            )
            
            db.session.add(negocio)
            db.session.commit()
            
            flash('Negocio registrado exitosamente.', 'success')
            return redirect(url_for('negocios.ver_negocio', negocio_id=negocio.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar negocio: {str(e)}', 'danger')
            return render_template('negocios/registrar.html', personas=personas)
    
    return render_template('negocios/registrar.html', personas=personas)

@negocios_bp.route('/<int:negocio_id>')
@login_required
def ver_negocio(negocio_id):
    """Ver detalles de un negocio"""
    negocio = Negocio.query.get_or_404(negocio_id)
    
    # Verificar permisos
    if negocio.persona_propietaria.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para ver este registro.', 'danger')
        return redirect(url_for('negocios.listar_negocios'))
    
    fotografias = Fotografia.query.filter_by(negocio_id=negocio_id, tipo_fotografia='negocio').all()
    return render_template('negocios/ver.html', negocio=negocio, fotografias=fotografias)

@negocios_bp.route('/<int:negocio_id>/editar', methods=['GET', 'POST'])
@login_required
def editar_negocio(negocio_id):
    """Editar información de un negocio"""
    negocio = Negocio.query.get_or_404(negocio_id)
    personas = Persona.query.filter_by(usuario_id=current_user.id, activo=True).all()
    
    if negocio.persona_propietaria.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para editar este registro.', 'danger')
        return redirect(url_for('negocios.listar_negocios'))
    
    if request.method == 'POST':
        try:
            negocio.nombre = request.form.get('nombre')
            negocio.descripcion = request.form.get('descripcion')
            negocio.tipo_actividad = request.form.get('tipo_actividad')
            negocio.direccion = request.form.get('direccion')
            negocio.ciudad = request.form.get('ciudad')
            negocio.departamento = request.form.get('departamento')
            negocio.telefono = request.form.get('telefono')
            negocio.email = request.form.get('email')
            negocio.sitio_web = request.form.get('sitio_web')
            negocio.observaciones = request.form.get('observaciones')
            negocio.fecha_actualizacion = datetime.utcnow()
            
            db.session.commit()
            flash('Negocio actualizado exitosamente.', 'success')
            return redirect(url_for('negocios.ver_negocio', negocio_id=negocio.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar negocio: {str(e)}', 'danger')
    
    return render_template('negocios/editar.html', negocio=negocio, personas=personas)

@negocios_bp.route('/<int:negocio_id>/eliminar', methods=['POST'])
@login_required
def eliminar_negocio(negocio_id):
    """Eliminar un negocio (soft delete)"""
    negocio = Negocio.query.get_or_404(negocio_id)
    
    if negocio.persona_propietaria.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para eliminar este registro.', 'danger')
        return redirect(url_for('negocios.listar_negocios'))
    
    try:
        negocio.activo = False
        db.session.commit()
        flash('Negocio eliminado exitosamente.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar negocio: {str(e)}', 'danger')
    
    return redirect(url_for('negocios.listar_negocios'))
