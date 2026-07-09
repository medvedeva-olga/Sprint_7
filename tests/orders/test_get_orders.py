import allure

class TestGetOrders:

    @allure.title('В тело ответа возвращается список заказов')
    def test_get_orders_returns_orders_list(self, order_methods):
        response = order_methods.get_orders()

        assert (response.status_code == 200 and 
                'orders' in response.json() and
                isinstance(response.json()['orders'], list))