from flask import request, render_template, redirect, url_for, flash, Blueprint
from flask_login import login_required
from app.extensions import db
from app.models import Miembro
from app.miembros import bp_miembro

@bp_miembro.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html', miembros=miembros)

@bp_miembro.route("/create", methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('miembro/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Hash password if provided, or set a default one
        from app.extensions import bcrypt
        hashed_pw = bcrypt.generate_password_hash(password if password else "123456").decode('utf-8')
        
        miembro = Miembro(nombre=nombre, email=email, username=username, password=hashed_pw)
        db.session.add(miembro)
        db.session.commit()
        flash('Miembro creado exitosamente.', 'success')
        return redirect(url_for('bp_miembro.index'))

@bp_miembro.route("/edit/<int:id>", methods=['GET', 'POST'])
@login_required
def edit(id):
    miembro = Miembro.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('miembro/edit.html', miembro=miembro)
    elif request.method == 'POST':
        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        miembro.username = request.form.get('username')
        # Only update password if provided
        password = request.form.get('password')
        if password:
            from app.extensions import bcrypt
            miembro.password = bcrypt.generate_password_hash(password).decode('utf-8')
            
        db.session.commit()
        flash('Miembro actualizado exitosamente.', 'success')
        return redirect(url_for('bp_miembro.index'))

@bp_miembro.route("/delete/<int:id>")
@login_required
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    if miembro.id == 1: # Protegemos al primer usuario (usualmente el admin)
        flash('No se puede eliminar el usuario administrador.', 'danger')
        return redirect(url_for('bp_miembro.index'))
    db.session.delete(miembro)
    db.session.commit()
    flash('Miembro eliminado exitosamente.', 'warning')
    return redirect(url_for('bp_miembro.index'))
