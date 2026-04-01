from config.base_test import BaseTest


class TestCreateUser(BaseTest):

    def test_create_user(self):
        user = self.user_api.create_user()

        print(user.name)