class Urls:

    BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/api'
    CREATE_USER_URL = BASE_URL + '/signup'
    LOG_IN_USER_URL = BASE_URL + '/signin'
    ADD_ADVERT_URL = BASE_URL + '/create-listing'
    DELETE_ADVERT_URL = BASE_URL + '/listings/'
    EDIT_ADVERT_URL = BASE_URL + '/update-offer/'

class Data:
    MESSAGE_CREATE_SAME_COURIER = "Почта уже используется"
    LOG_IN_DATA_FULL = {'email': 'tea2355@yandex.ru', 'password': '12345'}
    DATA_1 = {'name': 'Tesla',
                     'category': 'Авто',
                     'condition': 'Новый',
                     'city': 'Москва',
                     'description': 'Tesla Model S',
                     'price': '12000000',
                     'images': ('Tesla.jpg', open(r'C:\Users\tea23\PycharmProjects\Sprint_11\images\Tesla.jpg', 'rb'), 'image/jpg')
              }
    DATA_EDIT_ADVERT_1 = {'name': 'Cybertruck',
                     'category': 'Книги',
                     'condition': 'Б/У',
                     'city': 'Санкт-Петербург',
                     'description': 'Tesla 2024 Cybertruck',
                     'price': '20000000',
                     'images': ('Cybertruck.jpg', open(r'C:\Users\tea23\PycharmProjects\Sprint_11\images\Cybertruck.jpg', 'rb'), 'image/jpg')
                          }
    DATA_2 = {'name': 'Библия', 'category': 'Книги', 'condition': 'Б/У', 'city': 'Москва', 'description': 'Библия', 'price': '1000'}
    DATA_3 = {'name': 'Яблоня', 'category': 'Садоводство', 'condition': 'Новый', 'city': 'Москва', 'description': 'Яблоня', 'price': '2000'}
    DATA_4 = {'name': 'Мячики для гольфа', 'category': 'Хобби', 'condition': 'Новый', 'city': 'Москва', 'description': 'Мячики для гольфа', 'price': '3000'}
    DATA_5 = {'name': 'Смартфон', 'category': 'Технологии', 'condition': 'Новый', 'city': 'Москва', 'description': 'Смартфон', 'price': '4000'}
    MESSAGE_DELETE_ADVERT = "Объявление удалено успешно"
    ID_DIFFERENT_USER_ADVERT = "2222"
    MESSAGE_EDIT_DIFFERENT_USER_ADVERT = "Оффер не найден или у вас нет прав на его редактирование"
