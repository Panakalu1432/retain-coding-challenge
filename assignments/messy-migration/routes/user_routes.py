from flask import Blueprint, request, jsonify
from controllers import user_controller

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/')
def home():
    return "User Management System"

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(user_controller.get_all_users())

@user_bp.route('/user/<user_id>', methods=['GET'])
def get_user(user_id):
    user = user_controller.get_user_by_id(user_id)
    return jsonify(user) if user else ("User not found", 404)

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    user_controller.create_user(data)
    return jsonify({"message": "User created"}), 201

@user_bp.route('/user/<user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user_controller.update_user(user_id, data)
    return jsonify({"message": "User updated"})

@user_bp.route('/user/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    user_controller.delete_user(user_id)
    return jsonify({"message": "User deleted"})

@user_bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return "Please provide a name to search", 400
    users = user_controller.search_users_by_name(name)
    return jsonify(users)

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = user_controller.login_user(data['email'], data['password'])
    if user:
        return jsonify({"status": "success", "user_id": user['id']})
    else:
        return jsonify({"status": "failed"}), 401
