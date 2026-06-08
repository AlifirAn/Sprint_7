import pytest
import random
import requests
import allure
from config import EndpointsCourier
from datetime import datetime
from helpers import generate_random_string 


@pytest.fixture
def generate_payload_for_new_courier():

    courier_credentials = []

    def _generate_courier_payload():
        with allure.step("Генерация случайных данных для нового курьера"):
            payload = {
                "login": generate_random_string(10),
                "password": generate_random_string(10),
                "firstName": generate_random_string(10)
            }
            courier_credentials.append({
            "login": payload["login"],
            "password": payload["password"]
            })
            return payload
    yield _generate_courier_payload

    # удаление после завершения теста
    for credentials in courier_credentials:
        with allure.step(f"Очистка: Авторизация под логином {credentials['login']} для получения ID"):
            login_response = requests.post(EndpointsCourier.LOGIN_COURIER, data=credentials)
        
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                with allure.step(f"Очистка: Отправка DELETE запроса для ID {courier_id}"):
                    delete_response = requests.delete(EndpointsCourier.DELETE_COURIER.format(courier_id=courier_id))
                    if delete_response.status_code != 200:
                        raise AssertionError(f"Не удалось удалить курьера с ID {courier_id} после теста")

@pytest.fixture
def create_courier(generate_payload_for_new_courier):
    payload = generate_payload_for_new_courier()
    with allure.step(f"Отправка запроса на создание курьера {payload['login']} в предусловии"):
        response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)

    with allure.step("Проверка успешности создания курьера в предусловии"):
        if response.status_code != 201:
            pytest.fail(
                f"ОШИБКА ПРИ ПОДГОТОВКЕ ПРЕДУСЛОВИЯ: Не удалось создать первого курьера в предусловии.\n"
                f"Ожидался код 201, но сервер вернул {response.status_code} {response.text}\n"
            )
    return payload

@pytest.fixture
def generate_login_payload_exist_courier(create_courier):
    payload = create_courier.copy() 
    if "firstName" in payload:
        del payload["firstName"]
    return payload

@pytest.fixture
def generate_payload_for_new_order():

    def _generate_order_payload():
        with allure.step("Генерация случайных данных для нового заказа"):
            payload = {
                "firstName": generate_random_string(10),
                "lastName": generate_random_string(10),
                "address": generate_random_string(10),
                "metroStation": generate_random_string(10),
                "phone": generate_random_string(10),
                "rentTime": random.randint(1, 5),
                "deliveryDate": datetime.today().strftime('%Y-%m-%d'),
                "comment": generate_random_string(10),
                "color": []
            }
        return payload
    return _generate_order_payload