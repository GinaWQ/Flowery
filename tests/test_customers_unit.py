
import pytest

from routes.customers import normalize_phone
from routes.promo import promo_discount
from routes.api_promo import validate_promo


# Тести нормалізації номера телефону

@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("+380 (50) 123-45-67", "380501234567"),
        ("050 123 45 67", "0501234567"),
        ("", ""),
        (None, ""),
    ],
)
def test_normalize_phone(raw, expected):
    assert normalize_phone(raw) == expected


# Тести розрахунку знижки

def test_promo_discount_calculates_amount():
    promo = {"discount_percent": 10}

    assert promo_discount(promo, 1000) == 100.0


def test_promo_discount_without_promo():
    assert promo_discount(None, 1000) == 0.0


# Тести перевірки промокоду

def test_validate_promo_valid():
    promo, error = validate_promo({
        "code": "welcome10",
        "discount_percent": 10,
    })

    assert error is None
    assert promo["code"] == "WELCOME10"


def test_validate_promo_invalid_discount():
    promo, error = validate_promo({
        "code": "WELCOME10",
        "discount_percent": 150,
    })

    assert promo is None
    assert error is not None
