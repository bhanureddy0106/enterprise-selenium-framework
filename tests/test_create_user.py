from pages.login_page import LoginPage
from pages.users_page import UsersPage


def test_create_user(driver):

    login = LoginPage(driver)

    login.open()

    login.login("admin@example.com", "Admin@123")

    users = UsersPage(driver)

    users.open_users_page()

    users.click_add_user()

    users.create_user(
        "Test User",
        "test123@gmail.com",
        "25",
        "Password@123"
    )