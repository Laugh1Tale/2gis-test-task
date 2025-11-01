import unittest
import requests
import time
from config import URL, TOKEN_URL, TITLE, LAT, LON, ADDITIONAL_INFO

class TestFavoritePlaces(unittest.TestCase):
    def setCookies(self):
        """Получениe токена и установка cookies перед тестом"""
        response = requests.post(TOKEN_URL)
        if response.status_code == 200 and response.cookies['token'] is not None : 
            cookies = {
                "token": response.cookies['token']
            }
        return cookies


    def setUp(self):
        self.url = URL
        self.cookies = self.setCookies()
        self.start_time = time.time()
        print(f"\n Запуск теста: {self._testMethodName}\n")


    def tearDown(self):
        execution_time = time.time() - self.start_time
        print(f"Время выполнения: {execution_time:.2f}с")


    def send_request(self, data):
        return requests.post(
            self.url,
            data=data,
            cookies=self.cookies
        )
    

    def print_info(self, test_name, data, status_code, response_data):
        if ADDITIONAL_INFO:
            print(test_name)
            #print(f"Запрос: POST {self.url}")
            #print(f"Данные: {data}")
            print(f"Ответ: Status {status_code}")
            #print(f"Создано место с ID: {response_data['id']}")
            print(f"Ответ: {response_data}")
            if 'error' in response_data:
                if 'message' in response_data['error']:
                    print(f"Ошибка: {response_data['error']['message']}")



    def test_101_minimum_length(self):
        """Создание места с title с минимальной длиной  """
        test_name = "Тест 101: минимальная длина title"
        
        data = {
            "title": "A",
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        
        self.print_info(test_name, data, response.status_code, response_data)
    

    def test_102_maximum_length(self):
        """Создание места с title с максимальной длиной  """
        test_name = "Тест 102: максимальная длина title"
        
        data = {
            "title": "A"*999,
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        
        self.print_info(test_name, data, response.status_code, response_data)

    
    def test_103_different_symbols(self):
        """Создание места с title с различными символами"""
        test_name = "Тест 103: различные символы в title"
        
        data = {
            "title": "АБВ,ABC.200+-()\"\"",
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_111_empty_title(self):
        """Создание места с пустым title"""
        test_name = "Тест 111: пустой title"
        
        data = {
            "title": "",
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    #title из слишком большого числа символов должен вызывать ошибку, но этого не происходит
    def test_112_too_big_title(self):
        """Создание места с слишком большим title"""
        test_name = "Тест 112: слишком большой title"
        
        data = {
            "title": "A"*1000,
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)

    
    def test_113_null_title(self):
        """Создание места с null title"""
        test_name = "Тест 113: null значениe"
        
        data = {
            "title": None,
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)

    
    #по идее title состоящий только из пробелов должен вызывать ошибку
    def test_114_spaces_title(self):
        """Создание места с title c пробелами"""
        test_name = "Тест 114: пробелы"
        
        data = {
            "title": " ",
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)

    
    #не уверен, видно что при возврате title он преобразуется в строковый тип, не уверен что это ошибка
    def test_115_not_string_title(self):
        """Создание места с не строковым title"""
        test_name = "Тест 115: не строковый тип"
        
        data = {
            "title": 123,
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)

    
    def test_116_does_not_exist_title(self):
        """Создание места с отсутствующим title"""
        test_name = "Тест 116: отсутствует title"
        
        data = {
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)
    

    def test_201_minimum_value_lat(self):
        """Создание места с минимальным lat"""
        test_name = "Тест 201: минимальное значение"
        
        data = {
            "title": TITLE,
            "lat": -90,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)

    
    def test_202_maximum_value_lat(self):
        """Создание места с максимальным lat"""
        test_name = "Тест 202: максимальное значение"
        
        data = {
            "title": TITLE,
            "lat": 90,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)
        
    def test_203_zero_value_lat(self):
        """Создание места с нулевым lat"""
        test_name = "Тест 203: нулевое значение"
        
        data = {
            "title": TITLE,
            "lat": 0,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_204_float_value_lat(self):
        """Создание места с дробным lat"""
        test_name = "Тест 204: дробное значение"
        
        data = {
            "title": TITLE,
            "lat": 50.12345,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_211_too_big_lat(self):
        """Создание места с слишком большим lat"""
        test_name = "Тест 211: слишком большой lat"
        
        data = {
            "title": TITLE,
            "lat": 91,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_212_too_small_lat(self):
        """Создание места с слишком маленьким lat"""
        test_name = "Тест 212: слишком маленький lat"
        
        data = {
            "title": TITLE,
            "lat": -91,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    #не уверен, видно что при возврате lat он преобразуется в числовой тип, но должно ли так быть
    #например при lat = "50"
    def test_213_not_number_lat(self):
        """Создание места с не числовым lat"""
        test_name = "Тест 213: не числовой тип"
        
        data = {
            "title": TITLE,
            "lat": "abc",
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_214_null_lat(self):
        """Создание места с null lat"""
        test_name = "Тест 214: null значение"
        
        data = {
            "title": TITLE,
            "lat": None,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_215_does_not_exist_lat(self):
        """Создание места с отсутствующим lat"""
        test_name = "Тест 215: lat отсутствует"
        
        data = {
            "title": TITLE,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_301_minimum_value_lon(self):
        """Создание места с минимальным lon"""
        test_name = "Тест 301: минимальное значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": -180
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)

    
    def test_302_maximum_value_lon(self):
        """Создание места с максимальным lon"""
        test_name = "Тест 302: максимальное значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": 180
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)
        
    def test_303_zero_value_lon(self):
        """Создание места с нулевым lon"""
        test_name = "Тест 303: нулевое значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": 0
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_304_float_value_lon(self):
        """Создание места с дробным lon"""
        test_name = "Тест 304: дробное значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": 50.12345
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)    


    def test_311_too_big_lon(self):
        """Создание места с слишком большим lon"""
        test_name = "Тест 311: слишком большой lon"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": 181
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_312_too_small_lon(self):
        """Создание места с слишком маленьким lon"""
        test_name = "Тест 312: слишком маленький lon"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": -181
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    #не уверен, видно что при возврате lat он преобразуется в числовой тип, но должно ли так быть
    #например при lat = "50"
    def test_313_not_number_lon(self):
        """Создание места с не числовым lon"""
        test_name = "Тест 313: не числовой тип"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": "ABC"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_314_null_lon(self):
        """Создание места с null lon"""
        test_name = "Тест 314: null значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": None
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_315_does_not_exist_lon(self):
        """Создание места с отсутствующим lon"""
        test_name = "Тест 315: lon отсутствует"
        
        data = {
            "title": TITLE,
            "lat": LAT
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_401_blue_color(self):
        """Создание места с blue color"""
        test_name = "Тест 401: BLUE"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "BLUE"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_402_green_color(self):
        """Создание места с green color"""
        test_name = "Тест 402: GREEN"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "GREEN"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_403_red_color(self):
        """Создание места с red color"""
        test_name = "Тест 403: RED"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "RED"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_404_YELLOW_color(self):
        """Создание места с yellow color"""
        test_name = "Тест 404: YELLOW"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "YELLOW"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_405_none_color(self):
        """Создание места с none color"""
        test_name = "Тест 405: без цвета"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 200, 
            "Ожидался статус 200")
        response_data = response.json()
        self.assertIn("id", response_data, 
                     "В ответе должен быть ID созданного места")
        self.print_info(test_name, data, response.status_code, response_data)


    def test_411_not_valid_color(self):
        """Создание места с невалидным color"""
        test_name = "Тест 411: невалидный цвет"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "ORANGE"
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    #принимает blue как BLUE не уверен, что в этом есть проблема
    def test_412_lower_case_color(self):
        """Создание места с color в нижнем регистре"""
        test_name = "Тест 412: невалидный цвет"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : "blue"
        }

        response = self.send_request(data)

        #self.assertEqual(response.status_code, 400, 
        #    "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_413_empty_color(self):
        """Создание места с пустым color"""
        test_name = "Тест 413: пустая строка"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : ""
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_414_number_value_color(self):
        """Создание места с числовым color"""
        test_name = "Тест 414: числовое значение"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
            "color" : 123
        }

        response = self.send_request(data)

        self.assertEqual(response.status_code, 400, 
            "Ожидался статус 400")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)


    def test_511_without_token(self):
        """Создание места без токена"""
        test_name = "Тест 511: без токена"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
        }

        response =  requests.post(
            self.url,
            data=data
        )

        self.assertEqual(response.status_code, 401, 
            "Ожидался статус 401")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])     
        self.print_info(test_name, data, response.status_code, response_data)


    def test_512_not_valid_token(self):
        """Создание места с невалидным токеном"""
        test_name = "Тест 512: невалидный токен"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
        }
        self.cookies =  {
                "token": "abc123"
            }
        response = self.send_request(data)

        self.assertEqual(response.status_code, 401, 
            "Ожидался статус 401")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])     
        self.print_info(test_name, data, response.status_code, response_data)


    #токен является действительным больше 2 секунд (примерно 2.5)
    def test_513_expired_token(self):
        """Создание места с просроченным токеном"""
        test_name = "Тест 513: просроченный токен"
        
        data = {
            "title": TITLE,
            "lat": LAT,
            "lon": LON,
        }
        time.sleep(2.0)
        response = self.send_request(data)

        self.assertEqual(response.status_code, 401, 
            "Ожидался статус 401")
        response_data = response.json()
        self.assertIn('error', response_data)
        self.assertIn('message', response_data['error'])        
        self.print_info(test_name, data, response.status_code, response_data)
        


if __name__ == '__main__':
    unittest.main()