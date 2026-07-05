import requests
import allure
import urls

class TestGetOrders:

    @allure.title("Получение списка заказов с пагинацией")
    def test_get_orders_list_returns_data(self):
        response = requests.get(f"{urls.BASE_URL}{urls.ORDERS}?page=0&limit=10")
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)