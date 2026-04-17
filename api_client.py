import requests

BASE_URL = "https://v6.exchangerate-api.com/v6/2fb3538b3eb0307ae2ad8c7e/latest/{}"

def get_currency_rates(base: str) -> dict:
    """
    Делает GET запрос к API для получения курсов валют.
    :param base: Код базовой валюты (например, 'USD').
    :return: Словарь с данными ответа.
    :raises Exception: При ошибке сети или статусе, отличном от 200.
    """
    url = BASE_URL.format(base)
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Ошибка сервера: HTTP {response.status_code}")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка сети: {e}")