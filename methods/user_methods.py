import requests
import allure
from data import Urls

class UserMethods:

    @allure.step('Создание нового пользователя')
    def create_user(self, create_data):
        response = requests.post(Urls.CREATE_USER_URL, data=create_data)
        return response.status_code, response.json()

    @allure.step('Авторизация пользователя')
    def log_in_user(self, log_in_data):
        response = requests.post(Urls.LOG_IN_USER_URL, data=log_in_data)
        return response.status_code, response.json()