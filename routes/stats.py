"""Статистика адмін-панелі. Заповнює учасниця C."""
from flask import Blueprint

stats_bp = Blueprint('stats', __name__, url_prefix='/admin')


@stats_bp.route('/stats')
def stats():
    return 'Статистика: у розробці'