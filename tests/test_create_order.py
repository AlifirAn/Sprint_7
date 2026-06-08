import requests
import pytest
import allure
from config import EndpointsOrder

class TestCreateOrder:
    @allure.title('Когда создаешь заказ, можно указать допустимый цвет: {color}')
    @pytest.mark.parametrize("color", ["BLACK","GREY"])
    def test_create_order_with_one_color_success(self, generate_payload_for_new_order, color):
        payload = generate_payload_for_new_order()
        with allure.step(f"Отправка запроса создания заказа с цветом {color}"):
            payload["color"].append(color)
            order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        with allure.step("Проверка статус-кода 201 и наличия track в ответе"):
            assert order_response.status_code == 201
            assert "track" in order_response.json()

    @allure.title('Когда создаешь заказ, можно указать оба цвета')
    def test_create_order_with_both_color_success(self, generate_payload_for_new_order):
        payload = generate_payload_for_new_order()
        with allure.step("Отправка запроса создания заказа с двумя цветами BLACK и GREY"):
            payload["color"] = ["BLACK","GREY"]
            order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        with allure.step("Проверка статус-кода 201 и наличия track в ответе"):
            assert order_response.status_code == 201
            assert "track" in order_response.json()

    @allure.title('Когда создаешь заказ, можно не указывать цвет')
    def test_create_order_without_color_success(self, generate_payload_for_new_order):
        payload = generate_payload_for_new_order()
        with allure.step("Отправка запроса создания заказа без цвета"):
            del payload["color"]
            order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        with allure.step("Проверка статус-кода 201 и наличия track в ответе"):
            assert order_response.status_code == 201
            assert "track" in order_response.json()