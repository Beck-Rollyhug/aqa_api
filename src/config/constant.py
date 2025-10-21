BASE_URL = 'https://api.fast-api.senior-pomidorov.ru'
ENDPOINT_AUTH = "/api/v1/login/access-token"
ENDPOINT_ITEMS = "/api/v1/items"

AUTH_URL = f"{BASE_URL}{ENDPOINT_AUTH}"
AUTH_HEADERS = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json'
}

API_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

ITEM_URL = f"{BASE_URL}{ENDPOINT_ITEMS}"