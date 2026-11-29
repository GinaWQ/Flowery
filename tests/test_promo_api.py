
def test_validate_promo_success(client):
    response = client.post('/api/v1/promo/validate', json={
        'code': 'FLOWER10',
        'subtotal': 1000
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data['valid'] is True
    assert data['discount_amount'] == 100
    assert data['total'] == 900


def test_validate_promo_lowercase_code(client):
    response = client.post('/api/v1/promo/validate', json={
        'code': 'flower10',
        'subtotal': 1000
    })

    assert response.status_code == 200
    assert response.get_json()['valid'] is True


def test_validate_unknown_promo(client):
    response = client.post('/api/v1/promo/validate', json={
        'code': 'UNKNOWN999',
        'subtotal': 1000
    })

    assert response.status_code == 404


def test_validate_promo_without_subtotal(client):
    response = client.post('/api/v1/promo/validate', json={
        'code': 'FLOWER10'
    })

    assert response.status_code == 400


def test_validate_promo_negative_subtotal(client):
    response = client.post('/api/v1/promo/validate', json={
        'code': 'FLOWER10',
        'subtotal': -100
    })

    assert response.status_code == 400
