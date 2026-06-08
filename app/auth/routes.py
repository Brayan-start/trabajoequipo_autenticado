from flask import render_template, request, url_for, redirect, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db, bcrypt
from app.auth import auth_bp
from app.models import Miembro

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
        
    if request.method == "POST":
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        username = request.form.get("username")
        password = request.form.get("password")

        user_exists = Miembro.query.filter((Miembro.username == username) | (Miembro.email == email)).first()

        if user_exists:
            flash("El nombre de usuario o email ya existe", "danger")
            return redirect(url_for("auth.register"))

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        new_user = Miembro(
            nombre=nombre,
            email=email,
            username=username,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registro exitoso. Ahora puedes iniciar sesión.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
        
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = Miembro.query.filter_by(username=username).first()

        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            flash(f"Bienvenido de nuevo, {user.nombre}", "success")
            return redirect(url_for("bp_core.index"))

        flash("Nombre de usuario o contraseña incorrectos", "danger")

    return render_template("auth/login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Has cerrado sesión correctamente", "success")
    return redirect(url_for("bp_core.index"))
