import pytest
import random
import string
import requests
from config import EndpointsCourier
from datetime import datetime


@pytest.fixture
def generate_payload_for_new_courier():

    courier_credentials = []

    def _generate_payload():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        # генерируем логин, пароль и имя курьера
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        courier_credentials.append({
            "login": payload["login"],
            "password": payload["password"]
        })
        return payload
    yield _generate_payload

    # удаление после завершения теста
    for credentials in courier_credentials:

        login_response = requests.post(EndpointsCourier.LOGIN_COURIER, data=credentials)
        
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                # Если ID найден, удаляем курьера из базы данных
                delete_response = requests.delete(EndpointsCourier.DELETE_COURIER.format(courier_id=courier_id))
                if delete_response.status_code != 200:
                    raise AssertionError(f"Не удалось удалить курьера с ID {courier_id} после теста" f"Ожидался код 200, но сервер вернул: {delete_response.status_code} - {delete_response.text}"
    )
                
@pytest.fixture
def generate_payload_for_new_order():

    def _generate_payload():
        
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        firstName = generate_random_string(10)
        lastName = generate_random_string(10)
        address = generate_random_string(10)
        metroStation = generate_random_string(10)
        phone = generate_random_string(10)
        rentTime = random.randint(1, 5)
        deliveryDate = datetime.today().strftime('%Y-%m-%d')
        comment = generate_random_string(10)
        color = []

        payload = {
            "firstName": firstName,
            "lastName": lastName,
            "address": address,
            "metroStation": metroStation,
            "phone": phone,
            "rentTime": rentTime,
            "deliveryDate": deliveryDate,
            "comment": comment,
            "color": color
        }
        return payload
    return _generate_payload