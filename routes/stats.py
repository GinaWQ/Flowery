
"""Статистика адміністративної панелі."""
from flask import Blueprint, render_template

from auth import admin_required
from models import get_db

stats_bp = Blueprint('stats', __name__, url_prefix='/admin')


@stats_bp.route('/stats')
@admin_required
def stats():
    db = get_db()

    # Загальна кількість замовлень.
    total_orders = db.execute(
        'SELECT COUNT(*) FROM orders'
    ).fetchone()[0]

    # Виручка без скасованих замовлень.
    revenue = db.execute(
        "SELECT COALESCE(SUM(total), 0) FROM orders "
        "WHERE status != 'cancelled'"
    ).fetchone()[0]

    # Топ-3 букетів за кількістю проданих одиниць.
    top_products = db.execute(
        """
        SELECT product_name, SUM(quantity) AS sold
        FROM order_items
        JOIN orders ON orders.id = order_items.order_id
        WHERE orders.status != 'cancelled'
        GROUP BY product_name
        ORDER BY sold DESC, product_name
        LIMIT 3
        """
    ).fetchall()

    return render_template(
        'admin/stats.html',
        total_orders=total_orders,
        revenue=revenue,
        top_products=top_products,
    )
