from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import SessionLocal
from models import Usuario
from flask_bcrypt import Bcrypt

auth_routes = Blueprint('auth_routes', __name__)
bcrypt = Bcrypt()

# 🧱 REGISTRO
@auth_routes.route('/register', methods=['POST'])
def register():
    db = SessionLocal()
    data = request.get_json()

    # 🔹 Claves deben coincidir con las que envía Flutter
    nombre = data.get("nombre")
    correo = data.get("correo")
    contrasena = data.get("contrasena")
    tipo_usuario = data.get("tipo_usuario")
    telefono = data.get("telefono")

    # Validación de campos obligatorios
    if not all([nombre, correo, contrasena, tipo_usuario]):
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    hashed_pw = bcrypt.generate_password_hash(contrasena).decode('utf-8')
    nuevo_usuario = Usuario(
        Nombre=nombre,
        Correo=correo,
        Contrasena=hashed_pw,
        TipoUsuario=tipo_usuario,
        # si agregas columna Telefono en BD, pon:
        Telefono=telefono
    )

    try:
        db.add(nuevo_usuario)
        db.commit()
        return jsonify({"message": "Usuario registrado correctamente"}), 201
    except IntegrityError:
        db.rollback()
        return jsonify({"error": "El correo ya está registrado"}), 409
    finally:
        db.close()

@auth_routes.route('/login', methods=['POST'])
def login():
    db = SessionLocal()
    data = request.get_json()

    correo = data.get("correo")
    contrasena = data.get("contrasena")

    if not correo or not contrasena:
        return jsonify({"error": "Faltan datos"}), 400

    user = db.query(Usuario).filter(Usuario.Correo == correo).first()

    if user and bcrypt.check_password_hash(user.Contrasena, contrasena):
        return jsonify({
            "message": "Inicio de sesión exitoso",
            "idUsuario": user.IdUsuario,
            "nombre": user.Nombre,
            "tipoUsuario": user.TipoUsuario
        }), 200
    else:
        return jsonify({"error": "Credenciales incorrectas"}), 401