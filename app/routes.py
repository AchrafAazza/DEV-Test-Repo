from flask import Blueprint, render_template, jsonify
from datetime import datetime


main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home():
    return render_template('index.html')


@main_bp.route('/api/info')
def api_info():
    return jsonify({
        'message': 'Welcome to Flask App',
        'timestamp': datetime.now().isoformat(),
        'status': 'running'
    })


@main_bp.route('/api/hello/<name>')
def hello(name):
    return jsonify({
        'message': f'Hello, {name}!',
        'name': name
    })
