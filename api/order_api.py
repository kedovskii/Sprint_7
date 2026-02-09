import requests
from constants import BASE_URL, ORDERS_CREATE_ENDPOINT, ORDERS_LIST_ENDPOINT, REQUEST_TIMEOUT


class OrderAPI:
    def __init__(self):
        self.base_url = BASE_URL
    
    def create_order(self, order_data):
        url = f"{self.base_url}{ORDERS_CREATE_ENDPOINT}"
        return requests.post(url, json=order_data, timeout=REQUEST_TIMEOUT)
    
    def get_orders_list(self):
        url = f"{self.base_url}{ORDERS_LIST_ENDPOINT}"
        return requests.get(url, timeout=REQUEST_TIMEOUT)
