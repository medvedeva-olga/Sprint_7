import pytest
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods
from urls import BASE_URL, ORDERS_URL, COURIER_URL

@pytest.fixture
def courier_methods():
    return CourierMethods(f'{BASE_URL}{COURIER_URL}')

@pytest.fixture
def order_methods():
    return OrderMethods(f'{BASE_URL}{ORDERS_URL}')

@pytest.fixture
def cleanup_courier_data(courier_methods):
    courier_data = {"login": None, "password": None}
    
    yield courier_data

    courier_login = courier_data.get("login")
    courier_password =  courier_data.get("password")
    if courier_login and courier_password:
        courier_methods.delete_courier_by_login_password(
            courier_data['login'], courier_data['password'])
 
@pytest.fixture
def new_courier(courier_methods):
    courier_data, response = courier_methods.create_new_courier()

    yield courier_data, response

    if response.status_code == 201:
        courier_methods.delete_courier_by_login_password(
            courier_data['login'], courier_data['password'])

@pytest.fixture
def authorized_courier(new_courier, courier_methods):
    courier_data = new_courier[0]
    payload = {
        "login": courier_data['login'],
        "password": courier_data['password']
    }
    response = courier_methods.login_courier(payload)
    return {"login": courier_data['login'], 
            "password" : courier_data['password'],
            "firstName" : courier_data['firstName'],
            "id" : response.json()["id"]}

        
@pytest.fixture
def new_order(order_methods):
    params, response  = order_methods.create_order()
    if response.status_code == 201:
        params["track"] = response.json()["track"]
    yield params, response
        
@pytest.fixture
def existing_order(new_order, order_methods):
    order_data, _ = new_order
    response = order_methods.get_order_by_track(order_data["track"])
    return response.json()["order"]
    