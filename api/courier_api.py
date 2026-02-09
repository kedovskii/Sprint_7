import requests
from constants import (
    BASE_URL, 
    COURIER_CREATE_ENDPOINT, 
    COURIER_LOGIN_ENDPOINT,
    COURIER_DELETE_ENDPOINT,
    REQUEST_TIMEOUT
)


class CourierAPI:
    def __init__(self):
        self.base_url = BASE_URL
    
    def create_courier(self, courier_data):
        url = f"{self.base_url}{COURIER_CREATE_ENDPOINT}"
        return requests.post(url, json=courier_data, timeout=REQUEST_TIMEOUT)
    
    def login_courier(self, credentials):
        url = f"{self.base_url}{COURIER_LOGIN_ENDPOINT}"
        return requests.post(url, json=credentials, timeout=REQUEST_TIMEOUT)
    
    def delete_courier(self, courier_id):
        url = f"{self.base_url}{COURIER_DELETE_ENDPOINT}/{courier_id}"
        return requests.delete(url, timeout=REQUEST_TIMEOUT)
