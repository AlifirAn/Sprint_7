import requests
import pytest
import allure
from config import EndpointsOrder

class TestCreateOrder:
    @allure.title('Когда создаешь заказ, можно указать один из цветов — BLACK или GREY')
    @pytest.mark.parametrize("color", [["BLACK"],["GREY"]])
    def test_create_order_with_one_color_success(self, generate_payload_for_new_order, color):
        payload = generate_payload_for_new_order()
        payload["color"] = color
        order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        #assert order_response.status_code == 201
        assert "track" in order_response.json()

    @allure.title('Когда создаешь заказ, можно указать оба цвета')
    def test_create_order_with_both_color_success(self, generate_payload_for_new_order):
        payload = generate_payload_for_new_order()
        payload["color"] = ["BLACK","GREY"]
        order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        assert order_response.status_code == 201
        assert "track" in order_response.json()

    @allure.title('Когда создаешь заказ, можно не указывать цвет')
    def test_create_order_without_color_success(self, generate_payload_for_new_order):
        payload = generate_payload_for_new_order()
        del payload["color"]
        order_response = requests.post(EndpointsOrder.CREATE_ORDER, json=payload)
        assert order_response.status_code == 201
        assert "track" in order_response.json()