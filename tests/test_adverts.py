import allure
from methods.adverts_methods import AdvertsMethods
from conftests import *


class TestAdverts:

    @allure.title("Успешное создание объявления в любой категории")
    @pytest.mark.parametrize(
        'advert_data',
        [
            Data.DATA_1,
            Data.DATA_2,
            Data.DATA_3,
            Data.DATA_4,
            Data.DATA_5
        ]
    )
    def test_create_advert(self, get_auth_token, advert_data):
        advert_methods = AdvertsMethods()
        auth_token = get_auth_token
        status_code, text= advert_methods.add_advert(advert_data, auth_token)
        assert status_code == 201

    @allure.title("Успешное редактирование любого поля объявления")
    def test_edit_advert(self, get_auth_token):
        advert_methods = AdvertsMethods()
        auth_token = get_auth_token
        _, text = advert_methods.add_advert(Data.DATA_1, auth_token)
        advert_id = text.get("id")
        status_code,_ = advert_methods.edit_advert(advert_id, auth_token, Data.DATA_EDIT_ADVERT_1)
        assert status_code == 200

    @allure.title("Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование")
    def test_edit_advert_different_user(self, get_auth_token):
        advert_methods = AdvertsMethods()
        auth_token = get_auth_token
        advert_id = Data.ID_DIFFERENT_USER_ADVERT
        status_code, text = advert_methods.edit_advert(advert_id, auth_token, Data.DATA_EDIT_ADVERT_1)
        assert status_code == 401 and text.get("message") == Data.MESSAGE_EDIT_DIFFERENT_USER_ADVERT

    @allure.title("Успешное удаление объявления")
    def test_delete_advert(self, get_auth_token):
        advert_methods = AdvertsMethods()
        auth_token = get_auth_token
        _, text = advert_methods.add_advert(Data.DATA_5, auth_token)
        advert_id = text.get("id")
        status_code, text = advert_methods.delete_advert(advert_id,auth_token)
        assert status_code == 200 and text.get("message") == Data.MESSAGE_DELETE_ADVERT
