
def test_get_customers(client):
    response = client.get('/api/v1/customers')

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_create_customer(client):
    response = client.post('/api/v1/customers', json={
        'full_name': 'Тестовий Клієнт',
        'phone': '+380991234567',
        'email': 'test@example.com',
        'address': 'м. Луцьк'
    })

    assert response.status_code == 201
    assert response.get_json()['full_name'] == 'Тестовий Клієнт'


def test_create_customer_duplicate_phone(client):
    response = client.post('/api/v1/customers', json={
        'full_name': 'Інший Клієнт',
        'phone': '+380501234567'
    })

    assert response.status_code == 409


def test_create_customer_invalid_data(client):
    response = client.post('/api/v1/customers', json={
        'full_name': '',
        'phone': '123'
    })

    assert response.status_code == 400


def test_get_nonexistent_customer(client):
    response = client.get('/api/v1/customers/9999')

    assert response.status_code == 404
