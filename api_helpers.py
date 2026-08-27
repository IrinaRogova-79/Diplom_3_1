import requests
import random
import string
import time


class StellarBurgersAPI:
    BASE_URL = "https://stellarburgers.education-services.ru/api"
    
    @staticmethod
    def generate_user_data():
        """Генерирует уникальные данные для пользователя"""
        name = "Test"
        surname = "Testov"
        cohort = "13"
        timestamp = str(int(time.time()))[-6:]
        digits = ''.join(random.choices(string.digits, k=3))
        email = f"{name.lower()}_{surname.lower()}_{cohort}_{timestamp}_{digits}@yandex.ru"
        password = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        
        return {
            "email": email,
            "password": password,
            "name": f"{name} {surname}"
        }
    
    @staticmethod
    def create_user(email, password, name):
        """Регистрирует пользователя через API"""
        url = f"{StellarBurgersAPI.BASE_URL}/auth/register"
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        response = requests.post(url, json=payload)
        return response.json()
    
    @staticmethod
    def delete_user(access_token):
        """Удаляет пользователя по токену"""
        url = f"{StellarBurgersAPI.BASE_URL}/auth/user"
        headers = {"Authorization": access_token}
        response = requests.delete(url, headers=headers)
        return response.json()