import allure

class TestAcceptOrder:


    @allure.title('Успешный запрос возвращает статус 200 и ок')
    def test_accept_order_success_status_and_message(self, existing_order, authorized_courier, order_methods):
        response = order_methods.accept_order(existing_order["id"], authorized_courier["id"])
        assert (response.status_code == 200 and
                response.json()["ok"] == True)

    @allure.title('Если не передать id курьера, запрос вернёт ошибку')
    def test_accept_order_without_courier_id_returns_400_error(self, existing_order, order_methods):
        response = order_methods.accept_order(existing_order["id"], None) 
        assert (response.status_code == 400 and
                response.json()["message"] == "Недостаточно данных для поиска")

    @allure.title('Если передать неверный id курьера, запрос вернёт ошибку')
    def test_accept_order_with_wrong_courier_id_returns_404_error(self, existing_order, order_methods):
        response = order_methods.accept_order(existing_order["id"], 0) 
        assert (response.status_code == 404 and
                response.json()["message"] == "Курьера с таким id не существует")

#По документации должен возвращаться код 400, а пориходит 404
    @allure.title('Если не передать id заказа, запрос вернёт ошибку')
    def test_accept_order_without_order_id_returns_400_error(self, authorized_courier, order_methods):
        response = order_methods.accept_order(None, authorized_courier["id"]) 
        assert (response.status_code == 400 and
                response.json()["message"] == "Недостаточно данных для поиска")

    @allure.title('Если передать неверный id заказа, запрос вернёт ошибку')
    def test_accept_order_with_wrong_order_id_returns_404_error(self, authorized_courier, order_methods):
        response = order_methods.accept_order(0, authorized_courier["id"]) 
        assert (response.status_code == 404 and
                response.json()["message"] == "Заказа с таким id не существует")