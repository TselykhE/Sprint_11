import pytest
import requests
from data import *

@pytest.fixture()
def get_auth_token():
    response = requests.post(Urls.LOG_IN_USER_URL, data=Data.LOG_IN_DATA_FULL)
    access_token = response.json().get('token').get('access_token')
    bearer_token = "Bearer " + access_token
    return bearer_token
