import requests
import pytest
import allure
from config import EndpointsCourier


class TestCreateCourier:
    
    @allure.title('Курьера можно создать(со всеми параметрами)')
    def test_create_courier_with_all_fields_success(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        signup_response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        assert signup_response.status_code == 201
        assert signup_response.json() == {"ok": True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_same_couriers_error(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        first_response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        second_response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        assert first_response.status_code == 201
        assert second_response.status_code == 409
        assert "Этот логин уже используется" in second_response.json()["message"]

    @allure.title('Чтобы создать курьера, нужно передать в ручку все обязательные поля')
    def test_create_courier_with_required_fields_success(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        del payload["firstName"]
        response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
    
    @allure.title('Если одного из полей (обязательных) нет, запрос возвращает ошибку')
    @pytest.mark.parametrize("missing_field", ["login","password"])
    def test_create_courier_without_required_field_error(self, generate_payload_for_new_courier, missing_field):
        payload = generate_payload_for_new_courier()
        del payload[missing_field]
        response = requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.json()["message"]

    @allure.title('Если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_create_couriers_with_same_login_error(self, generate_payload_for_new_courier):
        first_payload = generate_payload_for_new_courier()
        second_payload = generate_payload_for_new_courier()
        second_payload["login"] = first_payload["login"]
        first_response = requests.post(EndpointsCourier.CREATE_COURIER, json=first_payload)
        second_response = requests.post(EndpointsCourier.CREATE_COURIER, json=second_payload)
        assert first_response.status_code == 201
        assert second_response.status_code == 409
        assert "Этот логин уже используется" in second_response.json()["message"]
        