import helpers
import allure
import requests


class CourierMethods:
    def __init__(self, url):
        self.url = url

    @allure.step('Создать курьера')
    def create_new_courier(self, params = None):
        if params is None:
            params = self.generate_courier_data()
        response = requests.post(self.url, data=params)
        return params, response

    @staticmethod
    @allure.step('Сгенерировать данные курьера')
    def generate_courier_data():
        return {
            "login": helpers.generate_login(),
            "password": helpers.generate_password(),
            "firstName": helpers.generate_name()
        }

    @allure.step('Удалить курьера по id {id}')
    def delete_courier(self, id=None):
        api_url = self.url if id is None else f"{self.url}{id}"
        response = requests.delete(api_url)
        return response

    @allure.step('Удалить курьера по логину и паролю')
    def delete_courier_by_login_password(self, login, password):
        response = self.login_courier_with_login_password(login, password)
        if response.status_code == 200 and "id" in response.json():
            return self.delete_courier(response.json()['id'])

    @allure.step('Авторизовать курьера с набором данных')
    def login_courier(self, payload):
        response = requests.post(f'{self.url}login', data=payload)
        return response 
        
    @allure.step('Авторизовать курьера с логином и паролем')
    def login_courier_with_login_password(self, login, password):
        payload = {
            "login": login,
            "password": password
        }
        return self.login_courier(payload)
    
    @allure.step('Получить все заказы курьера с id {courier_id}')   
    def get_orders_count(self, courier_id):
        response = requests.get(f'{self.url}{courier_id}/ordersCount')
        return response
    
