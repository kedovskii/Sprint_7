import allure
import pytest
from api.order_api import OrderAPI
from constants import STATUS_OK


@allure.feature("Список заказов")
class TestOrdersList:
    """Тесты для проверки получения списка заказов"""
    
    @pytest.fixture
    def order_api(self):
        """Фикстура для API заказов"""
        return OrderAPI()
    
    @allure.title("Проверь, что в тело ответа возвращается список заказов")
    @allure.description("Проверяем, что API возвращает список заказов")
    def test_get_orders_list(self, order_api):
        """Тест получения списка заказов"""
        response = order_api.get_orders_list()
        
        # Проверяем статус код
        assert response.status_code == STATUS_OK, \
            f"Ожидался статус {STATUS_OK}, получен {response.status_code}"
        
        # Проверь, что в тело ответа возвращается список заказов
        response_data = response.json()
        assert "orders" in response_data, "В ответе отсутствует поле 'orders'"
        assert isinstance(response_data["orders"], list), \
            "Поле 'orders' должно быть списком"
