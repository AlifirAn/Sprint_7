import requests
import allure
from config import EndpointsOrder

class TestOrdersList:
    @allure.title('Список заказов - в тело ответа возвращается список заказов')
    def test_get_orders_list_success(self):
        with allure.step("Отправка запроса получения списка заказов"):
            list_response = requests.get(EndpointsOrder.GET_ORDERS_LIST)
        with allure.step("Проверка статус-кода 200 и наличия списка orders в ответе"):
            assert list_response.status_code == 200
            assert "orders" in list_response.json()