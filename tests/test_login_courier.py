import requests
import allure
import urls
from helpers.data_generator import generate_random_string
from helpers.courier_helper import CourierHelper

class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_success_courier_login(self):
        helper = CourierHelper()
        login = generate_random_string()
        password = generate_random_string()
        
        helper.register_courier(login, password, "ToLogin")
        
        response = helper.login_courier(login, password)
        
        assert response.status_code == 200
        assert "id" in response.json()
        
        # Удаляем курьера
        courier_id = response.json()["id"]
        helper.delete_courier_by_id(courier_id)

    @allure.title("Ошибка при авторизации с неверным паролем")
    def test_login_with_wrong_password_error(self):
        helper = CourierHelper()
        response = helper.login_courier(generate_random_string(), "wrong_password_xyz")
        
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

    @allure.title("Проверка ошибки 400 при авторизации без пароля")
    def test_login_missing_field_error(self):
        payload = {"login": generate_random_string()}
        
        response = requests.post(f"{urls.BASE_URL}{urls.LOGIN_COURIER}", json=payload)
        
    
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"