from flask import Blueprint, request, jsonify
from app.services.user_service import UserService
from app.utils.security import Security
from app.utils.validators import validate_email, validate_password

user_bp = Blueprint('users', __name__)
user_service = UserService()

@user_bp.route('/users', methods=['GET'])
@Security.token_required
def get_users(user_id):
    users = user_service.get_all_users()
    return jsonify([user.to_dict() for user in users]), 200

@user_bp.route('/user/<int:user_id>', methods=['GET'])
@Security.token_required
def get_user(user_id):
    user = user_service.get_user_by_id(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['username', 'email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400

    # Validate email and password
    if not validate_email(data['email']):
        return jsonify({'error': 'Invalid email format'}), 400
    
    if not validate_password(data['password']):
        return jsonify({'error': 'Password does not meet requirements'}), 400

    try:
        user = user_service.create_user(data)
        return jsonify(user.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({'error': 'Missing email or password'}), 400

    user = user_service.get_user_by_email(data['email'])
    if not user:
        return jsonify({'error': 'Invalid credentials'}), 401

    if not Security.verify_password(data['password'], user.password_hash):
        return jsonify({'error': 'Invalid credentials'}), 401

    token = Security.generate_token(user.id)
    return jsonify({'token': token, 'user': user.to_dict()}), 200