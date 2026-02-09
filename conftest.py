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
def courier_cleanup(courier_api):
    """Фикстура для очистки курьеров после теста"""
    couriers_to_delete = []
    
    def register_courier(courier_data):
        """Регистрирует курьера для удаления после теста"""
        couriers_to_delete.append(courier_data)
    
    yield register_courier
    
    # Cleanup после теста - выполнится даже если тест упал
    for courier_data in couriers_to_delete:
        login_response = courier_api.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]
        })
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                courier_api.delete_courier(courier_id)


@pytest.fixture
def created_courier(courier_api, courier_helper, courier_cleanup):
    """Создает курьера, удаляет после теста"""
    courier_data = courier_helper.generate_courier_data()
    response = courier_api.create_courier(courier_data)
    
    # Регистрируем для удаления
    if response.status_code == 201:
        courier_cleanup(courier_data)
    
    yield {"data": courier_data, "response": response}
