class Message:
    # Успешный ответ при регистрации
    EXPECTED_REGISTER_SUCCESS = {
        "success": True,
        "user": {
            "email": "test@example.com",
            "name": "Test User"
        }
    }

    # Ошибка: пользователь уже существует
    EXPECTED_USER_EXISTS = {
        "success": False,
        "message": "User already exists"
    }

    # Ошибка: не все поля заполнены
    EXPECTED_MISSING_FIELDS = {
        "success": False,
        "message": "Email, password and name are required fields"
    }

    # Успешный логин
    EXPECTED_LOGIN_SUCCESS = {
        "success": True,
        "user": {
            "email": "test@example.com",
            "name": "Test User"
        }
    }

    # Ошибка логина
    EXPECTED_LOGIN_FAILED = {
        "success": False,
        "message": "email or password are incorrect"
    }

    # Ошибка: не авторизован
    EXPECTED_UNAUTHORIZED = {
        "success": False,
        "message": "You should be authorised"
    }

    # Ошибка: не переданы ингредиенты
    EXPECTED_NO_INGREDIENTS = {
        "success": False,
        "message": "Ingredient ids must be provided"
    }


class TestData:
    # Валидный и невалидный хеш ингредиентов
    VALID_INGREDIENTS_HASH = ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
    INVALID_INGREDIENT_HASH = ["invalid-hash-123-avadakedavra"]