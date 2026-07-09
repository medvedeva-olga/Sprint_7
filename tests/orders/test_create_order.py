import allure
import pytest
import data

class TestCreateOrder:

    @allure.title('Создание заказа с разными вариантами цвета')
    @pytest.mark.parametrize('color', data.COLOR_VARIANTS)
    def test_create_order_with_different_colors_returns_track(self, color, order_methods):
        payload = order_methods.generate_order_data()
        payload['color'] = color
        _, response = order_methods.create_order(payload)

        assert (response.status_code == 201 and
                'track' in response.json() and
                isinstance(response.json()['track'], int))