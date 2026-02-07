import pytest
from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from helpers.courier_helpers import CourierHelper
from helpers.order_helpers import OrderHelper


@pytest.fixture
def courier_api():
    return CourierAPI()


@pytest.fixture
def courier_helper():
    return CourierHelper()


@pytest.fixture
def order_api():
    return OrderAPI()


@pytest.fixture
def order_helper():
    return OrderHelper()


@pytest.fixture
def created_courier(courier_api, courier_helper):
    """Создает курьера, удаляет после теста"""
    courier_data = courier_helper.generate_courier_data()
    response = courier_api.create_courier(courier_data)
    
    yield {"data": courier_data, "response": response}
    
    # Удаляем курьера после теста
    if response.status_code == 201:
        login_response = courier_api.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]
        })
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                courier_api.delete_courier(courier_id)
