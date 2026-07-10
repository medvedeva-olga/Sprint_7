import allure
import messages

class TestAcceptOrder:


    @allure.title('Принятие заказа - успех')
    def test_accept_order_success_status_and_message(self, existing_order, authorized_courier, order_methods):
        response = order_methods.accept_order(existing_order["id"], authorized_courier["id"])
        
        assert response.status_code == 200
        assert response.json()["ok"] == True

    @allure.title('Принятие заказа без id курьера вернёт ошибку')
    def test_accept_order_without_courier_id_returns_400_error(self, existing_order, order_methods):
        response = order_methods.accept_order(existing_order["id"], None) 
        
        assert response.status_code == 400
        assert response.json()["message"] == messages.ORDER_ACCEPT_MISSING_DATA

    @allure.title('Принятие заказа с неверным id курьера вернёт ошибку')
    def test_accept_order_with_wrong_courier_id_returns_404_error(self, existing_order, order_methods):
        response = order_methods.accept_order(existing_order["id"], 0) 
        
        assert response.status_code == 404
        assert response.json()["message"] == messages.ORDER_ACCEPT_COURIER_NOT_FOUND

#По документации должен возвращаться код 400, а пориходит 404
    @allure.title('Принятие заказа без id заказа вернёт ошибку')
    def test_accept_order_without_order_id_returns_400_error(self, authorized_courier, order_methods):
        response = order_methods.accept_order(None, authorized_courier["id"]) 
        
        assert response.status_code == 400
        assert response.json()["message"] == messages.ORDER_ACCEPT_MISSING_DATA

    @allure.title('Принятие заказа с неверным id заказа вернёт ошибку')
    def test_accept_order_with_wrong_order_id_returns_404_error(self, authorized_courier, order_methods):
        response = order_methods.accept_order(0, authorized_courier["id"]) 
        
        assert response.status_code == 404
        assert response.json()["message"] == messages.ORDER_ACCEPT_ORDER_NOT_FOUND