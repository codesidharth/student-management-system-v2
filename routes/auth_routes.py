from flask import Blueprint,request,jsonify
from extensions import db
from models.user_model import User
from flask_jwt_extended import create_access_token

auth_bp =Blueprint('auth', __name__)

@auth_bp.route('/register', methods = ['POST'])
def register():
    data = request.json

    if not data:
        return jsonify({"error": "Invalid data"}), 400

    existing = User.query.filter_by(username=data.get('username')).first()

    if existing:
        return jsonify({"error": "User already exists"}), 400

    user = User(
        username=data.get('username'),
        password=data.get('password')
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "user registered"})

#LOGIN
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    user = User.query.filter_by(username=data.get('username')).first()

    print("Entered username:", data.get('username'))
    print("Entered password:", data.get('password'))

    if user:
        print("DB password:", user.password)
    else:
        print("User not found")

    if not user or user.password != data.get('password'):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user.id))
    return jsonify({"token": token})

    return jsonify({'token': token})