import allure
import pytest
from api.order_api import OrderAPI
from helpers.order_helpers import OrderHelper
from constants import STATUS_CREATED


@allure.feature("Создание заказа")
class TestCreateOrder:
    """Тесты для проверки создания заказа"""
    
    @pytest.fixture
    def order_api(self):
        """Фикстура для API заказов"""
        return OrderAPI()
    
    @pytest.fixture
    def order_helper(self):
        """Фикстура для вспомогательных функций заказов"""
        return OrderHelper()
    
    @allure.title("Параметризованный тест создания заказа с разными цветами")
    @allure.description("Проверяем все варианты указания цвета через параметризацию")
    @pytest.mark.parametrize("color,description", [
        (["BLACK"], "только BLACK"),
        (["GREY"], "только GREY"),
        (["BLACK", "GREY"], "оба цвета"),
        ([], "пустой список цветов")
    ])
    def test_create_order_parametrized(self, order_api, order_helper, color, description):
        """Параметризованный тест создания заказа"""
        # Проверь, что можно указать один из цветов — BLACK или GREY
        # Проверь, что можно указать оба цвета
        # Проверь, что можно совсем не указывать цвет
        order_data = order_helper.generate_order_data(color=color if color else None)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED} для {description}, получен {response.status_code}"
        
        # Проверь, что тело ответа содержит track
        response_data = response.json()
        assert "track" in response_data, f"В ответе отсутствует поле 'track' для {description}"
        assert isinstance(response_data["track"], int), \
            f"Поле 'track' должно быть числом для {description}"
        assert response_data["track"] > 0, \
            f"Track должен быть положительным числом для {description}"
