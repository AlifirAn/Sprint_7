BASE_URL = "https://qa-scooter.praktikum-services.ru"

class EndpointsCourier:
    CREATE_COURIER = f"{BASE_URL}/api/v1/courier"
    LOGIN_COURIER = f"{BASE_URL}/api/v1/courier/login"
    DELETE_COURIER = f"{BASE_URL}/api/v1/courier/{{courier_id}}"

class EndpointsOrder:
    CREATE_ORDER = f"{BASE_URL}/api/v1/orders"
    GET_ORDERS_LIST = f"{BASE_URL}/api/v1/orders"