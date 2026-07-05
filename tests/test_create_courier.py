import requests
import allure
import urls
from helpers.data_generator import generate_random_string
from helpers.courier_helper import CourierHelper

class TestCreateCourier:

    @allure.title("Успешное создание курьера со всеми обязательными полями")
    def test_success_create_courier(self):
        helper = CourierHelper()
        login = generate_random_string()
        password = generate_random_string()
        
        response = helper.register_courier(login, password, "Ivan")
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Удаляем курьера прямо внутри теста
        login_response = helper.login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            helper.delete_courier_by_id(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_two_identical_couriers(self):
        helper = CourierHelper()
        login = generate_random_string()
        password = generate_random_string()
        
        # Создаем первого
        helper.register_courier(login, password, "Twin1")
        
        # Пытаемся создать второго с тем же логином
        response = helper.register_courier(login, password, "Twin2")
        
        assert response.status_code == 409
        assert response.json().get("message") == "Этот логин уже используется. Попробуйте другой."
        
        # Удаляем первого курьера
        login_response = helper.login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            helper.delete_courier_by_id(courier_id)

    @allure.title("Ошибка при создании курьера без пароля")
    def test_create_courier_missing_password_error(self):
        payload = {"login": generate_random_string(), "firstName": "NoPass"}
        
        response = requests.post(f"{urls.BASE_URL}{urls.CREATE_COURIER}", json=payload)
        
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для создания учетной записи"