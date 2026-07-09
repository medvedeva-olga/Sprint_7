import allure

class TestGetOrder:

    @allure.title('Успешный запрос возвращает объект с заказом')
    def test_get_order_returns_order_data(self, new_order, order_methods):
        order_data, _ = new_order
        response = order_methods.get_order_by_track(order_data["track"])
        assert (response.status_code == 200 and 
                "order" in response.json() and
                order_methods.check_order_response(response, order_data))
        
    @allure.title('Запрос без номера заказа возвращает ошибку')
    def test_get_order_without_id_returns_400_error(self, order_methods):
        response = order_methods.get_order_by_track("") 
        assert (response.status_code == 400 and
                response.json()["message"] == "Недостаточно данных для поиска")

    @allure.title('Запрос с несуществующим заказом возвращает ошибку')
    def test_get_order_with_not_existing_id_returns_404_error(self, order_methods):
        response = order_methods.get_order_by_track(0) 
        assert (response.status_code == 404 and
                response.json()["message"] == "Заказ не найден")

