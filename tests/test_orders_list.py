import requests
import allure
from config import EndpointsOrder

class TestOrdersList:
    @allure.title('Когда создаешь заказ, можно не указывать цвет')
    def test_get_orders_list_success(self):
        list_response = requests.get(EndpointsOrder.GET_ORDERS_LIST)
        assert list_response.status_code == 200
        assert "orders" in list_response.json()