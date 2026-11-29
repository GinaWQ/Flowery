# Тестування застосунку Flowery

## Як запустити тести
```bash
source .venv/Scripts/activate
pytest
```
Покриття коду:
```bash
pytest --cov=app --cov=models --cov=routes --cov-report=term-missing
```

## Учасник A: відгуки і core API
### Core API
| Тест | Що перевіряє | Очікуваний результат |
|---|---|---|
| test_api_index_lists_resources | GET /api/v1/ | 200, є список ресурсів |
| test_unknown_api_address_returns_json_404 | GET /api/v1/nothing | 404 у форматі JSON |

### Відгуки: unit
| Тест | Що перевіряє | Очікуваний результат |
|---|---|---|
| test_valid_feedback_has_no_errors | Коректний відгук | Немає помилок |
| test_boundary_ratings_are_valid (параметр) | Оцінки 1 і 5 | Без помилок |
| test_invalid_ratings_are_errors (параметр) | 0, 6, '5', True, None | Помилка |
| test_empty_message_is_error | Текст з пробілів | Помилка |
| test_message_longer_than_1000_is_error | 1001 символ | Помилка |
| test_message_of_1000_chars_is_valid | 1000 символів (межа) | Без помилок |
| test_email_without_at_is_error | Email без @ | Помилка |
| test_none_body_is_error | Немає тіла | Повідомлення про JSON |

### Відгуки: integration
| Тест | Запит | Очікуваний результат |
|---|---|---|
| test_get_feedback_empty_database | GET /api/v1/feedback | 200, порожній список |
| test_create_feedback_returns_201 | POST | 201, заголовок Location |
| test_invalid_rating_returns_400 | POST з rating 9 | 400 |
| test_hidden_feedback_is_not_listed | Прихований відгук | Не в списку |
| test_delete_without_key_returns_401 | DELETE без ключа | 401 |
| test_delete_with_wrong_key_returns_403 | DELETE з хибним ключем | 403 |
| test_delete_with_key_returns_204_then_404 | DELETE двічі | 204, потім 404 |

## Учасник B: товари
<!-- Заповнює B -->


## Учасник C: клієнти і промокоди

### Unit-тести

| Тест | Що перевіряє | Очікуваний результат |
|---|---|---|
| test_normalize_phone | Очищення номера телефону від зайвих символів | Тільки цифри |
| test_promo_discount_calculates_amount | Розрахунок знижки 10% від 1000 грн | 100 грн |
| test_promo_discount_without_promo | Розрахунок без промокоду | 0 грн |
| test_validate_promo_valid | Перевірка правильного промокоду | Дані валідні |
| test_validate_promo_invalid_discount | Перевірка знижки понад 100% | Помилка валідації |

### Integration-тести клієнтів

| Тест | Запит | Очікуваний результат |
|---|---|---|
| test_get_customers | GET /api/v1/customers | 200, список клієнтів |
| test_create_customer | POST /api/v1/customers | 201, клієнта створено |
| test_create_customer_duplicate_phone | POST з повторним телефоном | 409 |
| test_create_customer_invalid_data | POST з некоректними даними | 400 |
| test_get_nonexistent_customer | GET /api/v1/customers/9999 | 404 |

### Integration-тести промокодів

| Тест | Запит | Очікуваний результат |
|---|---|---|
| test_validate_promo_success | POST /api/v1/promo/validate | 200, знижка 100 грн, сума 900 грн |
| test_validate_promo_lowercase_code | POST з кодом flower10 | 200 |
| test_validate_unknown_promo | POST з невідомим кодом | 404 |
| test_validate_promo_without_subtotal | POST без суми замовлення | 400 |
| test_validate_promo_negative_subtotal | POST з від'ємною сумою | 400 |


## Результати
<!-- Скріншоти і покриття: A -->