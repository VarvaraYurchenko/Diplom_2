import requests
import allure
from urls import URL


class OrderMethods:
    @staticmethod
    @allure.step('Создание заказа')
    def create_order(ingredients, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        body = {"ingredients": ingredients}
        return requests.post(URL.ORDERS_URL, json=body, headers=headers)
