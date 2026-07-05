import requests
import allure
import urls

class CourierHelper:
    
    @allure.step("Регистрация нового курьера через API")
    def register_courier(self, login, password, first_name="Ivan"):
        payload = {"login": login, "password": password, "firstName": first_name}
        return requests.post(f"{urls.BASE_URL}{urls.CREATE_COURIER}", json=payload)

    @allure.step("Авторизация курьера (логин) через API")
    def login_courier(self, login, password):
        payload = {"login": login, "password": password}
        return requests.post(f"{urls.BASE_URL}{urls.LOGIN_COURIER}", json=payload)

    @allure.step("Удаление курьера по его ID")
    def delete_courier_by_id(self, courier_id):
        return requests.delete(f"{urls.BASE_URL}{urls.DELETE_COURIER}{courier_id}")