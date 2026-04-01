import allure
import requests
from config.headers import Headers
from services.users.payloads import Payload
from services.users.endpoints import Endpoints
from helpers.helper import Helper
from services.users.models.model_user import UserResponse


class UserApi(Helper):
    def __init__(self):
        self.headers = Headers()
        self.endpoints = Endpoints()
        self.payloads = Payload()

    @allure.step("create user")
    def create_user(self) -> list:
        response = requests.post(
            url=self.endpoints.create_user,
            headers=self.headers.basic,
            json=self.payloads.create_user()
        )
        return self.validate_response(response, UserResponse)


