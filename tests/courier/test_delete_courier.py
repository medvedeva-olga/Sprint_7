import allure


class TestDeleteCourier:

    @allure.title('Успешное удаление курьера')
    def test_delete_courier_success(self, authorized_courier, courier_methods):
        response = courier_methods.delete_courier(authorized_courier["id"]) 
        assert (response.status_code == 200 and
        response.text == '{"ok":true}')

#По документации должен возвращаться код 400, а пориходит 404
    @allure.title('Запрос без id возвращает ошибку')
    def test_delete_courier_without_id_returns_400_error(self, courier_methods):
        response = courier_methods.delete_courier() 
        assert (response.status_code == 400 and
                response.json()["message"] == "Недостаточно данных для удаления курьера")
 
    @allure.title('Запрос с несуществующим id возвращает ошибку')
    def test_delete_courier_without_id_returns_404_error(self, courier_methods):
        response = courier_methods.delete_courier(0) 
        assert (response.status_code == 404 and
                response.json()["message"] == "Курьера с таким id нет.")
