from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Persona, Fotografia
from datetime import datetime

personas_bp = Blueprint('personas', __name__, url_prefix='/personas')

@personas_bp.route('/')
@login_required
def listar_personas():
    """Listar todas las personas registradas"""
    pagina = request.args.get('page', 1, type=int)
    personas = Persona.query.filter_by(usuario_id=current_user.id, activo=True).paginate(page=pagina, per_page=10)
    return render_template('personas/listar.html', personas=personas)

@personas_bp.route('/nueva', methods=['GET', 'POST'])
@login_required
def registrar_persona():
    """Registrar una nueva persona"""
    if request.method == 'POST':
        try:
            # Convertir fecha_nacimiento (cadena) a objeto date para SQLite
            fecha_nacimiento_str = request.form.get('fecha_nacimiento')
            fecha_nacimiento = None
            if fecha_nacimiento_str:
                try:
                    fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
                except ValueError:
                    flash('Formato de fecha inválido. Use AAAA-MM-DD.', 'danger')
                    return render_template('personas/registrar.html')

            persona = Persona(
                nombre=request.form.get('nombre'),
                apellido=request.form.get('apellido'),
                numero_identificacion=request.form.get('numero_identificacion'),
                tipo_identificacion=request.form.get('tipo_identificacion', 'Cédula'),
                email=request.form.get('email'),
                telefono=request.form.get('telefono'),
                direccion=request.form.get('direccion'),
                ciudad=request.form.get('ciudad'),
                departamento=request.form.get('departamento'),
                pais=request.form.get('pais', 'Colombia'),
                fecha_nacimiento=fecha_nacimiento,
                genero=request.form.get('genero'),
                observaciones=request.form.get('observaciones'),
                usuario_id=current_user.id
            )
            
            db.session.add(persona)
            db.session.commit()
            
            flash('Persona registrada exitosamente.', 'success')
            return redirect(url_for('personas.ver_persona', persona_id=persona.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al registrar persona: {str(e)}', 'danger')
            return render_template('personas/registrar.html')
    
    return render_template('personas/registrar.html')

@personas_bp.route('/<int:persona_id>')
@login_required
def ver_persona(persona_id):
    """Ver detalles de una persona"""
    persona = Persona.query.get_or_404(persona_id)
    
    # Verificar que pertenezca al usuario actual o que sea administrador
    if persona.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para ver este registro.', 'danger')
        return redirect(url_for('personas.listar_personas'))
    
    fotografias = Fotografia.query.filter_by(persona_id=persona_id, tipo_fotografia='persona').all()
    return render_template('personas/ver.html', persona=persona, fotografias=fotografias)

@personas_bp.route('/<int:persona_id>/editar', methods=['GET', 'POST'])
@login_required
def editar_persona(persona_id):
    """Editar información de una persona"""
    persona = Persona.query.get_or_404(persona_id)
    
    if persona.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para editar este registro.', 'danger')
        return redirect(url_for('personas.listar_personas'))
    
    if request.method == 'POST':
        try:
            persona.nombre = request.form.get('nombre')
            persona.apellido = request.form.get('apellido')
            persona.email = request.form.get('email')
            persona.telefono = request.form.get('telefono')
            persona.direccion = request.form.get('direccion')
            persona.ciudad = request.form.get('ciudad')
            persona.departamento = request.form.get('departamento')
            persona.genero = request.form.get('genero')
            persona.observaciones = request.form.get('observaciones')
            # Actualizar fecha de nacimiento si se proporcionó
            fecha_nacimiento_str = request.form.get('fecha_nacimiento')
            if fecha_nacimiento_str:
                try:
                    persona.fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
                except ValueError:
                    flash('Formato de fecha inválido. Use AAAA-MM-DD.', 'danger')
                    return render_template('personas/editar.html', persona=persona)
            persona.fecha_actualizacion = datetime.utcnow()
            
            db.session.commit()
            flash('Persona actualizada exitosamente.', 'success')
            return redirect(url_for('personas.ver_persona', persona_id=persona.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar persona: {str(e)}', 'danger')
    
    return render_template('personas/editar.html', persona=persona)

@personas_bp.route('/<int:persona_id>/eliminar', methods=['POST'])
@login_required
def eliminar_persona(persona_id):
    """Eliminar una persona (soft delete)"""
    persona = Persona.query.get_or_404(persona_id)
    
    if persona.usuario_id != current_user.id and not current_user.es_administrador:
        flash('No tienes permiso para eliminar este registro.', 'danger')
        return redirect(url_for('personas.listar_personas'))
    
    try:
        persona.activo = False
        db.session.commit()
        flash('Persona eliminada exitosamente.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar persona: {str(e)}', 'danger')
    
    return redirect(url_for('personas.listar_personas'))

@personas_bp.route('/buscar')
@login_required
def buscar_personas():
    """Búsqueda avanzada de personas"""
    consulta = request.args.get('q', '')
    criterio = request.args.get('criterio', 'nombre')
    
    if consulta:
        if criterio == 'nombre':
            personas = Persona.query.filter(
                (Persona.nombre.ilike(f'%{consulta}%') | Persona.apellido.ilike(f'%{consulta}%')),
                Persona.usuario_id == current_user.id,
                Persona.activo == True
            ).all()
        elif criterio == 'identificacion':
            personas = Persona.query.filter(
                Persona.numero_identificacion.ilike(f'%{consulta}%'),
                Persona.usuario_id == current_user.id,
                Persona.activo == True
            ).all()
        else:
            personas = []
        
        return render_template('personas/buscar_resultados.html', personas=personas, consulta=consulta, criterio=criterio)
    
    return render_template('personas/buscar.html')
