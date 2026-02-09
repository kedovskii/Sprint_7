import random
import string
from faker import Faker


class CourierHelper:
    def __init__(self):
        self.faker = Faker('en_US')
    
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))
    
    def generate_courier_data(self):
        return {
            "login": self.generate_random_string(10),
            "password": self.generate_random_string(10),
            "firstName": self.faker.first_name()
        }
