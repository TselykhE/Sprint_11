import allure
from methods.user_methods import UserMethods
from helpers import Helpers
from conftests import *


class TestUser:

    @allure.title("Успешная регистрация нового пользователя с уникальным email")
    def test_create_user(self):
        helpers_methods = Helpers()
        create_data = helpers_methods.generate_new_user_param()
        user_methods = UserMethods()
        status_code,_ = user_methods.create_user(create_data)
        assert status_code == 201

    @allure.title("Повторная регистрация пользователя")
    def test_create_same_user(self):
        helpers_methods = Helpers()
        create_data = helpers_methods.generate_new_user_param()
        user_methods = UserMethods()
        user_methods.create_user(create_data)
        status_code, text = user_methods.create_user(create_data)
        assert status_code == 400 and text.get('message') == Data.MESSAGE_CREATE_SAME_COURIER

    @allure.title("Успешная авторизация ранее зарегистрированного пользователя")
    def test_log_in_user(self):
        user_methods = UserMethods()
        status_code, _ = user_methods.log_in_user(Data.LOG_IN_DATA_FULL)
        assert status_code == 201
