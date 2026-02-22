import requests


response = requests.get('https://swapi.dev/api/starships/9/')
print(response.json().get('name'))

# А если запросить несуществующий ключ словаря?
print(response.json().get('my_name'))
