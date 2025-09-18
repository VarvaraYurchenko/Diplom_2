## Дипломный проект. Задание 2: Автотесты для API

### Студентка: Варвара Юрченко

## Когорта: 26

### Автотесты для API сервиса Stellar Burgers

## Ссылки
- 🍔 [Сайт Stellar Burgers](https://stellarburgers.nomoreparties.site)
- 🔧 [API-документация](https://code.s3.yandex.net/qa-automation-engineer//python-full/diploma/api-documentation.pdf?etag=3403196b527ca03259bfd0cb41163a89)

## Структура проекта


- **data** — папка с константами и тестовыми данными
  - `Message` — тексты ошибок из API 
  - `TestData` — тестовые данные 
- **generators** — генераторы тестовых данных
  - `generate_user_data()` — возвращает уникальные email, пароль и имя пользователя
- **methods** — методы API
  - `AuthMethods` — регистрация, авторизация и удаление пользователя
  - `OrderMethods` — создание заказа
- **tests** — папка с автотестами
  - `test_user_creation.py` — тесты на регистрацию пользователя
  - `test_login.py` — тесты на авторизацию пользователя
  - `test_order_creation.py` — тесты на создание заказа
- **conftest.py** — фикстуры для подготовки и очистки данных
  - `create_and_delete_user` — создаёт временного пользователя и удаляет его после теста
  - `get_available_ingredients` — получает актуальные хеши ингредиентов из API
- **urls.py** — базовый URL и эндпоинты API
- **requirements.txt** — зависимости
- **allure-results** — папка с результатами Allure (генерируется при запуске)

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты и записать отчет:</h>

> pytest --alluredir=./allure-results

### <h>3. Посмотреть отчет по прогону html</h>

> allure serve ./allure-results

## Описание реализованных тестов

### ✅ `test_user_creation.py`

#### `test_create_user_success`
Проверяет успешное создание уникального пользователя с валидными email, паролем и именем.  

#### `test_create_user_existing_email`
Проверяет, что нельзя зарегистрировать пользователя с email, который уже используется.  

#### `test_create_user_missing_field` (параметризованный)
Проверяет, что нельзя создать пользователя без одного из обязательных полей: email, password или name.  

---

### ✅ `test_login.py`

#### `test_login_existing_user`
Проверяет успешную авторизацию существующего пользователя.  

#### `test_login_invalid_email`
Проверяет, что вход невозможен при использовании несуществующего email.  

#### `test_login_invalid_password`
Проверяет, что вход невозможен при вводе неверного пароля.  

---

### ✅ `test_order_creation.py`

#### `test_create_order_with_auth_and_ingredients_success`
Проверяет успешное создание заказа с авторизацией и валидными ингредиентами.  

#### `test_create_order_without_ingredients_success`
Проверяет, что нельзя создать заказ без ингредиентов.  

#### `test_create_order_with_invalid_hash_success`
Проверяет поведение сервера при передаче невалидного хеша ингредиента.  

#### `test_create_order_without_auth_failed`
Проверяет, что неавторизованный пользователь не может создать заказ.  
