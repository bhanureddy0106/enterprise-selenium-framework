from pages.login_page import LoginPage
from pages.users_page import UsersPage


def test_user_list(driver):

    login = LoginPage(driver)

    login.open()

    login.login("admin@example.com", "Admin@123")

    users = UsersPage(driver)

    users.open_users_page()

    user_list = users.get_user_list()

    print("Total Users:", len(user_list))

    assert len(user_list) > 0