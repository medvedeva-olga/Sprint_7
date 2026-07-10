import allure
import pytest
import helpers
import messages

class TestLoginCourier:

    @allure.title('Авторизация курьера - успех')
    def test_login_courier_success(self, new_courier, courier_methods):
        courier_data, _ = new_courier       
        response = courier_methods.login_courier({
            "login": courier_data['login'],
            "password": courier_data['password']})
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
        
    @allure.title('Авторизация курьера с неправильным {incorrect_field} вернет ошибку')
    @pytest.mark.parametrize('incorrect_field', ['login', 'password'])
    def test_login_courier_with_incorrect_field_returns_error(self, incorrect_field, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            "login": courier_data['login'],
            "password": courier_data['password']
        }
        payload[incorrect_field] = helpers.generate_random_string(10)
        response = courier_methods.login_courier(payload)
        
        assert response.status_code == 404
        assert response.json()["message"] == messages.COURIER_LOGIN_NOT_FOUND

    @allure.title('Авторизация без поля {missing_field} возвращает ошибку')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_courier_with_empty_required_field_returns_error(self, missing_field, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            "login": courier_data['login'],
            "password": courier_data['password']
        }
        payload[missing_field] = ''
        response = courier_methods.login_courier(payload)
        
        assert response.status_code == 400
        assert response.json()["message"] == messages.COURIER_LOGIN_MISSING_DATA

    @allure.title('Авторизация несуществующего пользователя возвращает ошибку')
    def test_login_not_existing_courier_returns_error(self, courier_methods):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10)
        }
        response = courier_methods.login_courier(payload)
        
        assert response.status_code == 404
        assert response.json()['message'] == messages.COURIER_LOGIN_NOT_FOUND