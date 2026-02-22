import requests

response = requests.get('https://swapi.dev/api/starships/9/')
response = response.json()
# Напечатаем в терминале содержимое ответа сервера...
print(response)
# ...и его тип
print(type(response))