import allure
import pytest
import helpers
import messages

class TestCreateCourier:

    @allure.title('Создание курьера - успех')
    def test_create_courier_success(self, courier_methods, cleanup_courier_data):
        courier_data, response = courier_methods.create_new_courier()
        
        if response.status_code == 201:
            cleanup_courier_data['login'] = courier_data['login']
            cleanup_courier_data['password'] = courier_data['password']

        assert response.status_code == 201
        assert response.json()['ok']== True

    
    @allure.title('Cоздание двух одинаковых курьеров возвращает ошибку')
    def test_create_duplicate_courier_returns_error(self, new_courier, courier_methods):
        _, response = courier_methods.create_new_courier(new_courier[0])

        assert response.status_code == 409
        assert response.json()["message"] == messages.COURIER_CREATE_DUPLICATE

    @allure.title('Создание курьера без обязательноего поля {missed_field} возвращает ошибку')
    @pytest.mark.parametrize('missed_field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(self, missed_field, courier_methods):
        courier_data = courier_methods.generate_courier_data()
        courier_data.pop(missed_field)
        _, response = courier_methods.create_new_courier(courier_data)

        assert response.status_code == 400
        assert response.json()["message"] == messages.COURIER_CREATE_MISSING_DATA

    @allure.title('Создание курьера с уже существующим логином возвращает ошибку')
    def test_create_courier_with_existing_login_returns_error(self, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            'login': courier_data['login'],
            'password': helpers.generate_password(),
            'firstName': helpers.generate_name()
        }
        _, response = courier_methods.create_new_courier(payload)

        assert response.status_code == 409
        assert response.json()["message"] == messages.COURIER_CREATE_DUPLICATE
