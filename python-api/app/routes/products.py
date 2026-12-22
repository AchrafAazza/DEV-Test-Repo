from flask import Blueprint, jsonify

products_bp = Blueprint('products', __name__, url_prefix='/api/products')


@products_bp.route('/', methods=['GET'])
def get_products():
    products = [
        {'id': 1, 'name': 'Product A', 'price': 29.99},
        {'id': 2, 'name': 'Product B', 'price': 49.99}
    ]
    return jsonify(products)


@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = {'id': product_id, 'name': f'Product {product_id}', 'price': 39.99}
    return jsonify(product)
