"""Integration тести API товарів. Файл учасника B.

Використовують fixture client з conftest.py: тестова база, робоча db.sqlite не чіпається.
"""


def test_list_products_contains_seeded_bouquet(client):
    # Act
    response = client.get('/api/v1/products')

    # Assert
    assert response.status_code == 200
    names = [p['name'] for p in response.json['products']]
    assert 'Червона класика' in names


def test_create_product_returns_201_and_location(client):
    # Arrange
    payload = {'name': 'Білі піони', 'category': 'Букети', 'price': 890, 'stock': 6}

    # Act
    response = client.post('/api/v1/products', json=payload)

    # Assert
    assert response.status_code == 201
    assert response.headers['Location'].startswith('/api/v1/products/')
    assert response.json['name'] == 'Білі піони'


def test_create_product_with_empty_name_returns_400(client):
    # Arrange
    payload = {'name': '', 'category': 'Букети', 'price': 100}

    # Act
    response = client.post('/api/v1/products', json=payload)

    # Assert
    assert response.status_code == 400
    assert 'error' in response.json


def test_duplicate_name_returns_409(client):
    # Arrange: "Червона класика" присутня у стартових даних schema/04_shop.sql
    payload = {'name': 'Червона класика', 'category': 'Букети', 'price': 900}

    # Act
    response = client.post('/api/v1/products', json=payload)

    # Assert
    assert response.status_code == 409


def test_patch_changes_only_price(client):
    # Arrange: отримуємо ID стартового товару
    products = client.get('/api/v1/products').json['products']
    pid = products[0]['id']

    # Act
    response = client.patch(f'/api/v1/products/{pid}', json={'price': 750})

    # Assert
    assert response.status_code == 200
    assert response.json['price'] == 750


def test_delete_then_get_returns_404(client):
    # Arrange
    created = client.post(
        '/api/v1/products',
        json={'name': 'Лаванда', 'category': 'Букети', 'price': 420},
    ).json

    # Act
    delete_response = client.delete(f"/api/v1/products/{created['id']}")
    get_response = client.get(f"/api/v1/products/{created['id']}")

    # Assert
    assert delete_response.status_code == 204
    assert get_response.status_code == 404


def test_unknown_product_returns_404(client):
    # Act
    response = client.get('/api/v1/products/99999')

    # Assert
    assert response.status_code == 404
