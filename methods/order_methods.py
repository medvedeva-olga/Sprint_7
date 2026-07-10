import data
import helpers
import random
import allure
import requests


class OrderMethods:
    def __init__(self, url):
        self.url = url

    @allure.step('Создать заказ')
    def create_order(self, params = None):
        if params is None:
            params = self.generate_order_data()
        response = requests.post(self.url, json=params)
        return params, response   
        
    @allure.step('Получить заказ по трек номеру {track}')
    def get_order_by_track(self, track):
        response = requests.get(f'{self.url}track', params={"t":track})
        return response

    @allure.step('Получить список заказов')
    def get_orders(self):
         response = requests.get(self.url)
         return response  
      
    @allure.step('Принять заказ {id} курьером {courier_id}')
    def accept_order(self, id, courier_id):
        api_url = f'{self.url}accept/' if id is None else f'{self.url}accept/{id}'
        params_value="" if courier_id is None else {"courierId":courier_id}
        response = requests.put(api_url, params=params_value)
        return response
  
    @staticmethod
    @allure.step('Сгенерировать данные заказа')
    def generate_order_data():
        return {
            "firstName": helpers.generate_random_string(10),
            "lastName":  helpers.generate_random_string(10),
            "address":  helpers.generate_random_string(15),
            "metroStation": str(random.randint(1,50)),
            "phone":  helpers.generate_phone(),
            "rentTime":  random.randint(1,7),
            "deliveryDate": helpers.get_future_date(2),
            "comment":  helpers.generate_random_string(20),
            "color": random.choice(data.COLOR_VARIANTS)}
    
    @staticmethod
    @allure.step('Сравнить данные, полученные с сервера, с ожидаемыми')
    def check_order_response(response, expected_order_data):
        response_order_data = response.json()["order"]
        response_order_data["deliveryDate"] = helpers.get_date(response_order_data["deliveryDate"]) 
        result = True
        for key, value in expected_order_data.items():
            if not key in response_order_data or response_order_data[key] != value:
                result =  False
        return result
