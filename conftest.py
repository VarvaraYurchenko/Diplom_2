import pytest
from generators import generate_user_data
from methods.auth_methods import AuthMethods


@pytest.fixture(scope="function")
def create_and_delete_user():
    user_data = generate_user_data()
    AuthMethods.register_user(user_data)

    yield user_data

    login_response = AuthMethods.login_user(user_data["email"], user_data["password"])
    access_token = login_response.json()["accessToken"]

    AuthMethods.delete_user(access_token)


@pytest.fixture(scope="function")
def cleanup_user():
    user_data = {}

    yield user_data

    login_response = AuthMethods.login_user(user_data["email"], user_data["password"])
    access_token = login_response.json()["accessToken"]

    AuthMethods.delete_user(access_token)