import requests
import pytest
import allure
from config import EndpointsCourier

class TestLoginCourier:
    @allure.title('Курьер может авторизоваться')
    def test_login_courier_success(self, generate_payload_for_new_courier):
        # Получаем данные для курьера
        payload = generate_payload_for_new_courier()
        # Запрос на создание курьера
        requests.post(EndpointsCourier.CREATE_COURIER, data=payload)
        # Проверяем, что курьером можно залогиниться
        del payload["firstName"]
        login_response = requests.post(EndpointsCourier.LOGIN_COURIER, json=payload)
        assert login_response.status_code == 200
        assert "id" in login_response.json()

    @allure.title('Cистема вернёт ошибку, если неправильно указать логин или пароль')
    @pytest.mark.parametrize("wrong_field", ["login","password"])
    def test_login_courier_with_wrong_field_error(self, generate_payload_for_new_courier, wrong_field):
        payload = generate_payload_for_new_courier()
        requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        del payload["firstName"]
        payload[wrong_field] = "wrong_field"
        login_response = requests.post(EndpointsCourier.LOGIN_COURIER, json=payload)
        assert login_response.status_code == 404
        assert "Учетная запись не найдена" in login_response.json()["message"]

    @allure.title('Если какого-то поля нет, запрос возвращает ошибку')
    @pytest.mark.parametrize("missing_field", ["login","password"])
    def test_login_courier_without_required_field_error(self, generate_payload_for_new_courier, missing_field):
        payload = generate_payload_for_new_courier()
        requests.post(EndpointsCourier.CREATE_COURIER, json=payload)
        del payload["firstName"]
        del payload[missing_field]
        login_response = requests.post(EndpointsCourier.LOGIN_COURIER, json=payload)
        #тест стабильно падает по таймауту при логине без пароля, вероятно баг в сервисе
        assert login_response.status_code == 400
        assert "Недостаточно данных для входа" in login_response.json()["message"]

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку')
    def test_login_non_existent_courier_error(self, generate_payload_for_new_courier):
        payload = generate_payload_for_new_courier()
        del payload["firstName"]
        login_response = requests.post(EndpointsCourier.LOGIN_COURIER, json=payload)
        assert login_response.status_code == 404
        assert "Учетная запись не найдена" in login_response.json()["message"]
        
    
        