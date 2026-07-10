import allure
import messages

class TestGetOrder:

    @allure.title('Получение заказа - успех')
    def test_get_order_returns_order_data(self, new_order, order_methods):
        order_data, _ = new_order
        response = order_methods.get_order_by_track(order_data["track"])
        
        assert response.status_code == 200
        assert "order" in response.json()
        assert order_methods.check_order_response(response, order_data)
        
    @allure.title('Получение заказа без track номера возвращает ошибку')
    def test_get_order_without_id_returns_400_error(self, order_methods):
        response = order_methods.get_order_by_track("") 
        
        assert response.status_code == 400
        assert response.json()["message"] == messages.ORDER_GET_MISSING_DATA

    @allure.title('Получение заказа с несуществующим track номером возвращает ошибку')
    def test_get_order_with_not_existing_id_returns_404_error(self, order_methods):
        response = order_methods.get_order_by_track(0) 
        
        assert response.status_code == 404
        assert response.json()["message"] == messages.ORDER_GET_NOT_FOUND

