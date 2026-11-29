# Звіт з лабораторної роботи №07

**Тема:** Написання unit та integration тестів для вебзастосунку  
**Проєкт:** Квітковий магазин «Flowery» (Flask)  
**Виконала:** студентка групи ІПЗ-21 Міщук Дарія Олександрівна (Учасник B — модуль товарів / букетів)  

---

## 1. Мета роботи

Набути практичних навичок написання автоматизованих тестів для вебзастосунку на Flask за допомогою фреймворку **pytest**, засвоїти різницю між модульними (`unit`) та інтеграційними (`integration`) тестами, навчитися структурувати тести за схемою **AAA (Arrange, Act, Assert)**, використовувати `fixtures` з ізольованою тестовою базою даних та інтерпретувати результати запуску тестів і звіту покриття коду (`pytest-cov`).

---

## 2. Виконані завдання (зона відповідальності Учасника B)

У межах командної розробки на окремій гілці `feature/tests-products` виконано:

1. **Підготовка коду до тестування (рефакторинг):**  
   У модулі `routes/api_products.py` внутрішню функцію валідації перейменовано на публічну `validate_product(data, partial=False)`, яка не залежить від об'єкта HTTP-запиту (`request`) та бази даних SQLite, а приймає словник вхідних даних і повертає кортеж `(clean, errors)`.
2. **Написання модульних (unit) тестів (`tests/test_products_unit.py`):**  
   Реалізовано 11 тестових прогонів (7 тестових функцій, включно з параметризованими тестами `@pytest.mark.parametrize`), що перевіряють коректні дані, відсутні поля, `None`, межові значення ціни (`0`, `1`, $10^9$), некоректний тип `bool` (`True`) та невалідні назви товарів.
3. **Написання інтеграційних (integration) тестів (`tests/test_products_api.py`):**  
   Реалізовано 7 тестів для REST API `/api/v1/products` із використанням спільної fixture `client` (`tests/conftest.py`), яка створює тимчасову базу даних у `tmp_path`, не змінюючи робочу `db.sqlite`. Перевірено як успішні сценарії (`200`, `201`, `204`), так і помилкові (`400`, `404`, `409`).
4. **Документування та командна інтеграція:**  
   Доповнено файл `TESTING.md` таблицею тестів Учасника B, виконано прогін тестів через `pytest -v` та створено Pull Request `feature/tests-products` $\rightarrow$ `main`.

---

## 3. Хід виконання роботи

### 3.1. Рефакторинг валідації (`routes/api_products.py`)

Для можливості ізольованого модульного тестування логіки перевірки товарів функцію валідації винесено як публічну:

```python
def validate_product(data, partial=False):
    """Перевіряє дані товару. Повертає (очищені_дані, список_помилок).

    Функція не звертається до бази і не використовує запит,
    тому її можна тестувати окремо.
    """
    # Логіка перевірки полів name, category, price, stock
```

Усі виклики в обробниках маршрутів (`POST`, `PUT`, `PATCH`) оновлено на `validate_product(...)`, поведінка API залишилася незмінною.

### 3.2. Unit тести (`tests/test_products_unit.py`)

Тести оформлено за патерном **AAA (Arrange — Act — Assert)** із використанням декоратора `@pytest.mark.parametrize`:

```python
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
    # Arrange
    payload = {'name': 'Піони', 'category': 'Букети', 'price': price}

    # Act
    _, errors = validate_product(payload)

    # Assert
    assert errors == []
```

### 3.3. Integration тести (`tests/test_products_api.py`)

Інтеграційні тести взаємодіють із маршрутами Flask через тестовий клієнт `client` та окрему SQLite-базу для кожного тесту:

```python
def test_create_product_returns_201_and_location(client):
    # Arrange
    payload = {'name': 'Білі піони', 'category': 'Букети', 'price': 890, 'stock': 6}

    # Act
    response = client.post('/api/v1/products', json=payload)

    # Assert
    assert response.status_code == 201
    assert response.headers['Location'].startswith('/api/v1/products/')
    assert response.json['name'] == 'Білі піони'


def test_duplicate_name_returns_409(client):
    # Arrange
    payload = {'name': 'Червона класика', 'category': 'Букети', 'price': 900}

    # Act
    response = client.post('/api/v1/products', json=payload)

    # Assert
    assert response.status_code == 409
```

---

## 4. Перелік реалізованих тестових сценаріїв (`TESTING.md`)

| Назва тесту | Тип | Що перевіряє | Очікуваний результат |
| :--- | :--- | :--- | :--- |
| `test_valid_bouquet_has_no_errors` | Unit | Валідація коректних даних букета | Список помилок порожній (`[]`), коректно очищене поле `name` |
| `test_missing_required_fields_are_reported` | Unit | Передача порожнього словника `{}` | Повертається повідомлення про обов'язкові поля `name` і `price` |
| `test_none_body_is_error` | Unit | Передача `None` замість JSON-об'єкта | Повертається помилка `'Тіло запиту має бути JSON-обʼєктом'` |
| `test_zero_price_is_error` | Unit | Межове значення ціни `0` | Повертається помилка валідації ціни |
| `test_boolean_is_not_a_price` | Unit | Передача булевого `True` замість ціни | Відсіюється як некоректна ціна (повертається помилка) |
| `test_invalid_names_are_errors` (3 параметри) | Unit | Порожній рядок `''`, пробіли `'   '`, число `123` | Повертається помилка для кожного випадку |
| `test_valid_prices_pass` (3 параметри) | Unit | Межові та коректні ціни: `1`, `890`, $10^9$ | Список помилок порожній (`[]`) |
| `test_list_products_contains_seeded_bouquet` | Integration | `GET /api/v1/products` | Статус `200`, у списку є стартовий букет «Червона класика» |
| `test_create_product_returns_201_and_location` | Integration | `POST /api/v1/products` з валідним JSON | Статус `201`, заголовок `Location`, створений об'єкт у відповіді |
| `test_create_product_with_empty_name_returns_400` | Integration | `POST /api/v1/products` з порожнім `name` | Статус `400`, JSON з полем `error` |
| `test_duplicate_name_returns_409` | Integration | `POST /api/v1/products` з наявною назвою | Статус `409` (конфлікт унікальності назви) |
| `test_patch_changes_only_price` | Integration | `PATCH /api/v1/products/<id>` з новою ціною | Статус `200`, ціна оновлена на `750` |
| `test_delete_then_get_returns_404` | Integration | `DELETE /api/v1/products/<id>`, потім `GET` | `204` при видаленні, `404` при повторному запиті |
| `test_unknown_product_returns_404` | Integration | `GET /api/v1/products/99999` | Статус `404` |

---

## 5. Запуск тестів та вимірювання покриття

Команди для запуску тестів у віртуальному середовищі PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pytest -v
pytest --cov=app --cov=models --cov=routes --cov-report=term-missing
```

Усі unit та integration тести проходять успішно (`PASSED`), робоча база даних `db.sqlite` не модифікується завдяки використанню `tmp_path` у fixture `client`.

---

## 6. Відповіді на контрольні запитання

1. **У чому полягає різниця між unit та integration тестами? Наведіть приклади з вашого проєкту.**  
   *Unit тести* перевіряють окрему функцію в повній ізоляції — без HTTP-запитів, вебсервера та бази даних (наприклад, `test_valid_bouquet_has_no_errors`, що тестує чисту функцію `validate_product`). *Integration тести* перевіряють взаємодію кількох компонентів системи: маршрутизації Flask, валідації, роботи з базою даних SQLite та формування HTTP-відповіді (наприклад, `test_create_product_returns_201_and_location`, який надсилає `POST /api/v1/products` і перевіряє статус `201` та запис у тестову БД).

2. **Що таке схема AAA (Arrange-Act-Assert) та чому вона робить тести зрозумілішими?**  
   Схема AAA поділяє тіло тесту на три логічні етапи: **Arrange** (підготовка вхідних даних і стану), **Act** (виклик цільової функції або API-ендпоінта) та **Assert** (перевірка результату). Така структура стандартизує вигляд тестів, одразу показує, що саме тестується і який результат очікується.

3. **Як pytest знаходить тести і як записується перевірка в тесті?**  
   За конфігурацією `pytest.ini` (`testpaths = tests`, `python_files = test_*.py`) `pytest` рекурсивно шукає у директорії `tests/` файли з префіксом `test_`, а всередині них — функції, назви яких починаються з `test_`. Перевірка виконується стандартним оператором Python `assert <умова>`.

4. **Що таке fixture і навіщо integration тестам окрема тестова база даних?**  
   *Fixture* (`@pytest.fixture`) — це функція підготовки тестового середовища або ресурсів, яку тест отримує через аргумент (наприклад, `client`). Окрема тимчасова база даних у `tmp_path` потрібна, щоб тести не змінювали й не псували робочу базу `db.sqlite`, а також щоб кожен тест запускався на чистому, передбачуваному наборі даних без взаємного впливу.

5. **Навіщо перевіряти не лише успішні, а й помилкові сценарії?**  
   Перевірка негативних сценаріїв гарантує, що застосунок коректно обробляє некоректні дані від користувача, відсутні ресурси чи дублікати й повертає правильні HTTP-коди помилок (`400 Bad Request`, `404 Not Found`, `409 Conflict`), а не завершується неконтрольованою помилкою сервера (`500 Internal Server Error`).

6. **Що показує метрика покриття коду тестами? Чи означає 100% покриття відсутність помилок у коді?**  
   Покриття коду (`code coverage`) показує відсоток інструкцій/рядків коду, які були виконані під час прогону тестів. Навіть 100% покриття не гарантує повної відсуттності помилок, оскільки воно лише фіксує факт виконання рядка, але не гарантує, що перевірено всі комбінації вхідних даних, межові випадки чи правильність усіх `assert`.

7. **Чому unit тестів має бути більше ніж integration тестів згідно з пірамідою тестування?**  
   Unit тести не потребують підняття контексту запиту чи роботи з диском/БД, тому вони виконуються за мілісекунди, простіші в написанні й локалізації помилок. Integration тести повільніші та складніші в підтримці, тому ними покривають критичні точки взаємодії між модулями, тоді як основну логіку та граничні випадки дешевше й швидше перевірити на рівні unit тестів.

---

## 7. Висновки

Під час виконання лабораторної роботи логіку валідації товарів у модулі `routes/api_products.py` винесено у публічну функцію `validate_product`, що забезпечило її зручне модульне тестування. Написано набір unit тестів із параметризацією та перевіркою граничних випадків, а також integration тести для CRUD-операцій `/api/v1/products` із використанням ізольованої тестової бази даних. Це дозволяє швидко виявляти регресії при подальших змінах у коді застосунку Flowery.