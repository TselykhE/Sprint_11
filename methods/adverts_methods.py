from data import *
import requests
from requests_toolbelt import MultipartEncoder
import allure

class AdvertsMethods:

    @allure.step('Создание объявления')
    def add_advert(self, advert_data, auth_token):
        m = MultipartEncoder(fields=advert_data)
        response = requests.post(Urls.ADD_ADVERT_URL, data=m, headers={'Authorization': auth_token,'Content-Type': m.content_type})
        return response.status_code, response.json()

    @allure.step('Удаление объявления')
    def delete_advert(self, advert_id, auth_token):
        url = Urls.DELETE_ADVERT_URL + str(advert_id)
        response = requests.delete(url, headers={'Authorization': auth_token})
        return  response.status_code, response.json()

    @allure.step('Редактирование объявления')
    def edit_advert(self, advert_id, auth_token, new_advert_data):
        url = Urls.EDIT_ADVERT_URL + str(advert_id)
        m = MultipartEncoder(fields=new_advert_data)
        response = requests.patch(url, data=m, headers={'Authorization': auth_token,'Content-Type': m.content_type})
        return response.status_code, response.json()

    @allure.step('Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование')
    def edit_advert_different_user(self, advert_id, auth_token, new_advert_data):
        url = Urls.EDIT_ADVERT_URL + str(advert_id)
        m = MultipartEncoder(fields=new_advert_data)
