# найдите его через API и напечатайте в терминале информацию о нём в виде словаря.

from pprint import pprint

import requests

requests.packages.urllib3.disable_warnings()

# try нужен, чтобы при недоступности swapi.dev тесты не падали с ошибкой.
# Необходимые для проверки данные получаются в коде тестов
try:
    response = requests.get('https://swapi.dev/api/people?search=luke', verify=False)
    # response = requests.get('https://swapi.py4e.com/api/people?search=luke', verify=False) 
    characters = response.json().get('results')[0]
    pprint(characters)
except Exception:
    pass