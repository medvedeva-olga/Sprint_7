import allure
import messages


class TestDeleteCourier:

    @allure.title('Удаление курьера - успех')
    def test_delete_courier_success(self, authorized_courier, courier_methods):
        response = courier_methods.delete_courier(authorized_courier["id"]) 
        
        assert response.status_code == 200
        assert response.text == '{"ok":true}'

#По документации должен возвращаться код 400, а пориходит 404
    @allure.title('Удаление курьера без id возвращает ошибку')
    def test_delete_courier_without_id_returns_400_error(self, courier_methods):
        response = courier_methods.delete_courier() 
        
        assert response.status_code == 400
        assert response.json()["message"] == messages.COURIER_DELETE_MISSING_DATA
 
    @allure.title('Удаление курьера с несуществующим id возвращает ошибку')
    def test_delete_courier_without_id_returns_404_error(self, courier_methods):
        response = courier_methods.delete_courier(0) 
        
        assert response.status_code == 404
        assert response.json()["message"] == messages.COURIER_DELETE_NOT_FOUND
