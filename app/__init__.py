from flask import Flask
from app.extensions import db, bcrypt, login_manager
from flask_migrate import Migrate
import os

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    # Configuración
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trabajo_autenticado.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'clave_secreta_integracion_8_06'
    
    # Inicializar extensiones
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models import Miembro
        return Miembro.query.get(int(user_id))
    
    # Registro de Blueprints
    from app.auth.routes import auth_bp
    from app.core.routes import bp_core
    from app.miembros.routes import bp_miembro
    from app.tareas.routes import bp_tarea
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(bp_core, url_prefix='/')
    app.register_blueprint(bp_miembro, url_prefix='/miembros')
    app.register_blueprint(bp_tarea, url_prefix='/tareas')
    
    return app
