import requests
import pytest
import allure
import urls

class TestCreateOrder:

    @allure.title("Создание заказа с различными вариациями цветов")
    @pytest.mark.parametrize("order_color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, order_color):
        payload = {
            "firstName": "Naruto",
            "lastName": "Uzumaki",
            "address": "Konoha, 12 apt.",
            "metroStation": 4,
            "phone": "+7 999 888 77 66",
            "rentTime": 3,
            "deliveryDate": "2026-07-05",
            "comment": "Dattebayo!",
            "color": order_color
        }
        
        response = requests.post(f"{urls.BASE_URL}{urls.ORDERS}", json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()