"""API товарів: CRUD (GET, POST, PUT, PATCH, DELETE). Файл учасника B."""
import sqlite3

from flask import Blueprint, jsonify, request

from models import get_db
from routes.api_core import json_error

api_products_bp = Blueprint('api_products', __name__, url_prefix='/api/v1')

PRODUCT_COLUMNS = 'id, name, category, description, emoji, price, is_active, created_at'


def validate_product(data, partial=False):
    if not isinstance(data, dict):
        return None, ['Тіло запиту має бути JSON-обʼєктом']

    errors, clean = [], {}

    if not partial:
        missing = [f for f in ('name', 'category', 'price') if f not in data]
        if missing:
            errors.append('Відсутні поля: ' + ', '.join(missing))

    for field in ('name', 'category'):
        if field in data:
            value = data[field]
            if not isinstance(value, str) or not value.strip():
                errors.append(f'{field}: потрібен непорожній рядок')
            else:
                clean[field] = value.strip()

    if 'price' in data:
        price = data['price']
        if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
            errors.append('price: число більше 0')
        else:
            clean['price'] = price

    if 'emoji' in data:
        if not isinstance(data['emoji'], str) or not data['emoji'].strip():
            errors.append('emoji: непорожній рядок')
        else:
            clean['emoji'] = data['emoji'].strip()

    if 'description' in data:
        if data['description'] is None:
            clean['description'] = ''
        elif not isinstance(data['description'], str):
            errors.append('description: рядок або null')
        else:
            clean['description'] = data['description']

    return clean, errors


def _get_product(pid):
    row = get_db().execute(
        f'SELECT {PRODUCT_COLUMNS} FROM products WHERE id = ?', (pid,)
    ).fetchone()
    return dict(row) if row else None


@api_products_bp.route('/products', methods=['GET'])
def list_products():
    """Список активних товарів."""
    category = request.args.get('category')
    db = get_db()
    if category:
        rows = db.execute(
            f'SELECT {PRODUCT_COLUMNS} FROM products WHERE is_active = 1 AND category = ? ORDER BY id',
            (category,),
        ).fetchall()
    else:
        rows = db.execute(
            f'SELECT {PRODUCT_COLUMNS} FROM products WHERE is_active = 1 ORDER BY id'
        ).fetchall()
    return jsonify({'products': [dict(r) for r in rows], 'count': len(rows)}), 200


@api_products_bp.route('/products/<int:pid>', methods=['GET'])
def get_product(pid):
    """Один товар за ID."""
    product = _get_product(pid)
    if product is None or not product['is_active']:
        return json_error('Товар не знайдено', 404)
    return jsonify(product), 200


@api_products_bp.route('/products', methods=['POST'])
def create_product():
    """Створити товар."""
    clean, errors = validate_product(request.get_json(silent=True))
    if errors:
        return json_error('; '.join(errors), 400)

    db = get_db()
    try:
        cur = db.execute(
            'INSERT INTO products (name, category, description, emoji, price) '
            'VALUES (?, ?, ?, ?, ?)',
            (clean['name'], clean['category'], clean.get('description', ''),
             clean.get('emoji', '💐'), clean['price']),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return json_error('Товар з такою назвою вже існує', 409)

    new_id = cur.lastrowid
    return jsonify(_get_product(new_id)), 201, {'Location': f'/api/v1/products/{new_id}'}


@api_products_bp.route('/products/<int:pid>', methods=['PUT'])
def replace_product(pid):
    """Повністю замінити товар."""
    if _get_product(pid) is None:
        return json_error('Товар не знайдено', 404)

    clean, errors = validate_product(request.get_json(silent=True))
    if errors:
        return json_error('; '.join(errors), 400)

    db = get_db()
    try:
        db.execute(
            'UPDATE products SET name=?, category=?, description=?, emoji=?, price=? '
            'WHERE id=?',
            (clean['name'], clean['category'], clean.get('description', ''),
             clean.get('emoji', '💐'), clean['price'], pid),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return json_error('Товар з такою назвою вже існує', 409)
    return jsonify(_get_product(pid)), 200


@api_products_bp.route('/products/<int:pid>', methods=['PATCH'])
def update_product(pid):
    """Частково змінити товар."""
    if _get_product(pid) is None:
        return json_error('Товар не знайдено', 404)

    clean, errors = validate_product(request.get_json(silent=True), partial=True)
    if errors:
        return json_error('; '.join(errors), 400)
    if not clean:
        return json_error('Немає полів для оновлення', 400)

    assignments = ', '.join(f'{column} = ?' for column in clean)
    db = get_db()
    try:
        db.execute(f'UPDATE products SET {assignments} WHERE id = ?', (*clean.values(), pid))
        db.commit()
    except sqlite3.IntegrityError:
        return json_error('Товар з такою назвою вже існує', 409)
    return jsonify(_get_product(pid)), 200


@api_products_bp.route('/products/<int:pid>', methods=['DELETE'])
def delete_product(pid):
    """Видалити товар."""
    db = get_db()
    cur = db.execute('DELETE FROM products WHERE id = ?', (pid,))
    db.commit()
    if cur.rowcount == 0:
        return json_error('Товар не знайдено', 404)
    return '', 204
