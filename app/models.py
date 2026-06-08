from app.extensions import db
from flask_login import UserMixin

class Miembro(db.Model, UserMixin):
    __tablename__ = "miembros"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="user")
    
    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"

class Tarea(db.Model):
    __tablename__ = "tareas"
    
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(255), nullable=False)
    completado = db.Column(db.Boolean, nullable=False, default=False)
    
    def __repr__(self):
        return f"<TAREA: {self.descripcion} - {self.completado}>"
