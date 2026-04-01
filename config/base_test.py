from services.users.api import UserApi

class BaseTest():
    def setup_method(self):
        self.user_api = UserApi()