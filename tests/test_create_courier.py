import requests
import pytest
import allure
from config import EndpointsCourier


class TestCreateCourier:
    
    @allure.title('Курьера можно создать(со всеми параметрами)')
    def test_create_courier_with_all_fields_success(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        with allure.step("Отправка запроса создания курьера со всеми параметрами"):
            signup_response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        with allure.step("Проверка статус-кода 201 и сообщения об успехе"):
            assert signup_response.status_code == 201
            assert signup_response.json() == {"ok": True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_same_couriers_error(self, create_courier):
        first_courier_payload = create_courier
        with allure.step("Отправка повторного запроса создания с теми же данными курьера"):
            second_courier_response = requests.post(EndpointsCourier.CREATE_COURIER, json=first_courier_payload)
        with allure.step("Проверка статус-кода 409 и сообщения об ошибке"):
            assert second_courier_response.status_code == 409
            assert "Этот логин уже используется" in second_courier_response.json()["message"]

    @allure.title('Чтобы создать курьера, нужно передать в ручку все обязательные поля')
    def test_create_courier_with_required_fields_success(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        with allure.step("Отправка запроса создания курьера с только обязательными параметрами"):
            del payload["firstName"]
            response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        with allure.step("Проверка статус-кода 201 и сообщения об успехе"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}
    
    @allure.title('Если одного из полей (обязательных) нет, запрос возвращает ошибку')
    @pytest.mark.parametrize("missing_field", ["login","password"])
    def test_create_courier_without_required_field_error(self, generate_payload_for_new_courier, missing_field):
        payload = generate_payload_for_new_courier()
        with allure.step(f"Отправка запроса создания курьера без обязательного параметра {missing_field}"):
            del payload[missing_field]
            response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        with allure.step("Проверка статус-кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert "Недостаточно данных для создания учетной записи" in response.json()["message"]

    @allure.title('Если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_create_couriers_with_same_login_error(self, generate_payload_for_new_courier, create_courier):
        first_courier_payload = create_courier
        second_payload = generate_payload_for_new_courier()
        with allure.step(f"Отправка запроса создания курьера с логином как у первого курьера "):
            second_payload["login"] = first_courier_payload["login"]
            second_courier_response = requests.post(EndpointsCourier.CREATE_COURIER, json=second_payload)
        with allure.step("Проверка статус-кода 409 и сообщения об ошибке"):
            assert second_courier_response.status_code == 409
            assert "Этот логин уже используется" in second_courier_response.json()["message"]
        