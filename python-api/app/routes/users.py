from flask import Blueprint, jsonify

users_bp = Blueprint('users', __name__, url_prefix='/api/users')


@users_bp.route('/', methods=['GET'])
def get_users():
    users = [
        {'id': 1, 'name': 'Student 1', 'role': 'Developer'},
        {'id': 2, 'name': 'Student 2', 'role': 'Developer'}
    ]
    return jsonify(users)


@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = {'id': user_id, 'name': f'User {user_id}', 'role': 'Developer'}
    return jsonify(user)
