import allure
import pytest
import helpers

class TestCreateCourier:

    @allure.title('Запрос возвращает правильный код ответа')
    def test_create_courier_status_201(self, new_courier):
        _, response = new_courier
        assert response.status_code == 201

    @allure.title('Успешный запрос возвращает сообщение ок')
    def test_create_courier_success_message(self, new_courier):
        _, response = new_courier
        assert response.json()['ok'] == True

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, new_courier):
        _, response = new_courier

        assert (response.status_code == 201 and
                response.json()['ok']== True)

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier_returns_error(self, new_courier, courier_methods):
        _, response = courier_methods.create_new_courier(new_courier[0])

        assert (response.status_code == 409 and
                response.json()["message"] == 'Этот логин уже используется. Попробуйте другой.')

    @allure.title('Чтобы создать курьера, нужно передать в ручку обязательное поле {missed_field}')
    @pytest.mark.parametrize('missed_field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(self, missed_field, courier_methods):
        courier_data = courier_methods.generate_courier_data()
        courier_data.pop(missed_field)
        _, response = courier_methods.create_new_courier(courier_data)

        assert (response.status_code == 400 and
                response.json()["message"] == 'Недостаточно данных для создания учетной записи')

    @allure.title('Если логин уже существует, возвращается ошибка')
    def test_create_courier_with_existing_login_returns_error(self, new_courier, courier_methods):
        courier_data, _ = new_courier
        payload = {
            'login': courier_data['login'],
            'password': helpers.generate_password(),
            'firstName': helpers.generate_name()
        }
        _, response = courier_methods.create_new_courier(payload)

        assert (response.status_code == 409 and 
                response.json()["message"] == 'Этот логин уже используется. Попробуйте другой.')
