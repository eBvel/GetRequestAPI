import requests

url = "https://api.chucknorris.io/jokes/random"
print(url)

# Отправляем GET запрос.
response = requests.get(url)
# Выводим статус код ответа.
print(f"Статус код: {response.status_code}")

# Проверяем ожидаемый код ответа с фактическим.
try:
    assert response.status_code == 200
    print("УСПЕШНО: фактический статус код совпадает с ожидаемым.")
except AssertionError as e:
    print(f"ПРОВАЛ: фактический статус код отличается от ожидаемого\n{e}")

# Указываем кодировку UTF-8.
response.encoding = "utf-8"

# Выводим ответ в формате JSON.
print('\nRESPONSE (JSON):\n{')
for key, value in response.json().items():
    print(f"{key}: {value},")
print('}')