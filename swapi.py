# напечатать из кода информацию о десяти персонажах, живущих в далёкой-далёкой галактике

from pprint import pprint

import requests

requests.packages.urllib3.disable_warnings()


# try нужен, чтобы при недоступности swapi.dev тесты не падали с ошибкой.
# Необходимые для проверки данные получаются в коде тестов
try:
    response = requests.get('https://swapi.dev/api/people/', verify=False)
    # response = requests.get('https://swapi.py4e.com/api/people/', verify=False)
    characters = response.json().get('results')
    pprint(characters)
except Exception:
    pass
