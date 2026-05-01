from flask import Blueprint, request, jsonify
from services.user_service import create_user_table, signup_user, login_user

bp = Blueprint('auth', __name__)

@bp.before_app_first_request
def setup():
    create_user_table()

@bp.route('/api/signup', methods=['POST'])
def signup():
    data = request.get_json()
    try:
        signup_user(data['name'], data['email'], data['password'])
        return jsonify({'message': 'Signup successful!'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 400

@bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = login_user(data['email'], data['password'])
    if user:
        return jsonify({'message': 'Login successful!', 'user': {'id': user['id'], 'name': user['name'], 'email': user['email']}}), 200
    else:
        return jsonify({'message': 'Invalid email or password.'}), 401
