"""Unit тести валідації товарів (букетів). Файл учасника B.

Ці тести не використовують базу даних і Flask-клієнт: перевіряємо
лише логіку функції validate_product.
"""
import pytest

from routes.api_products import validate_product


def test_valid_bouquet_has_no_errors():
    # Arrange
    data = {'name': 'Білі піони', 'category': 'Букети', 'price': 890}

    # Act
    clean, errors = validate_product(data)

    # Assert
    assert errors == []
    assert clean['name'] == 'Білі піони'


def test_missing_required_fields_are_reported():
    # Arrange
    payload = {}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert len(errors) == 1
    assert 'name' in errors[0] and 'price' in errors[0]


def test_none_body_is_error():
    # Arrange & Act
    _, errors = validate_product(None)

    # Assert
    assert errors == ['Тіло запиту має бути JSON-обʼєктом']


def test_zero_price_is_error():
    # Arrange: межове значення (ціна має бути строго більшою за 0)
    payload = {'name': 'Троянди', 'category': 'Букети', 'price': 0}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert len(errors) == 1


def test_boolean_is_not_a_price():
    # Arrange: True у Python є підкласом int, тому bool треба відсікати окремо
    payload = {'name': 'Троянди', 'category': 'Букети', 'price': True}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert errors


@pytest.mark.parametrize('name', ['', '   ', 123])
def test_invalid_names_are_errors(name):
    # Arrange
    payload = {'name': name, 'category': 'Букети', 'price': 100}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert errors


@pytest.mark.parametrize('price', [1, 890, 10**9])
def test_valid_prices_pass(price):
    # Arrange: межі — мінімум 1, звичайне значення, дуже велике число
    payload = {'name': 'Піони', 'category': 'Букети', 'price': price}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert errors == []
