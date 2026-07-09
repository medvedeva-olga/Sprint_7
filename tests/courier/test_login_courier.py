import allure
import pytest
import helpers

class TestLoginCourier:

    @allure.title('Курьер может авторизоваться')
    def test_login_courier_success(self, new_courier, courier_methods):
        courier_data, _ = new_courier       
        response = courier_methods.login_courier({
            "login": courier_data['login'],
            "password": courier_data['password']})
        assert response.status_code == 200 
        
    @allure.title('Успешный запрос возвращает id')
    def test_login_courier_returns_id(self, new_courier, courier_methods):
        courier_data, _ = new_courier
        response = courier_methods.login_courier({
            "login": courier_data['login'],
            "password": courier_data['password']})
        assert ("id" in response.json() and
                isinstance(response.json()["id"], int))  

    @allure.title('Cистема вернёт ошибку, если неправильно указать {incorrect_field}')
    @pytest.mark.parametrize('incorrect_field', ['login', 'password'])
    def test_login_courier_with_incorrect_field_returns_error(self, incorrect_field, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            "login": courier_data['login'],
            "password": courier_data['password']
        }
        payload[incorrect_field] = helpers.generate_random_string(10)
        response = courier_methods.login_courier(payload)
        assert (response.status_code == 404 and
                response.json()["message"] =='Учетная запись не найдена')

    @allure.title('Если поля {missing_field} нет, запрос возвращает ошибку')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_courier_with_empty_required_field_returns_error(self, missing_field, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            "login": courier_data['login'],
            "password": courier_data['password']
        }
        payload[missing_field] = ''
        response = courier_methods.login_courier(payload)
        assert (response.status_code == 400 and
                response.json()["message"] =='Недостаточно данных для входа')

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку')
    def test_login_not_existing_courier_returns_error(self, courier_methods):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10)
        }
        response = courier_methods.login_courier(payload)
        assert (response.status_code == 404 and
                response.json()['message'] == 'Учетная запись не найдена')