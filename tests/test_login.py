
import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("username,password", [

    ("admin@example.com", "Admin@123"),
    ("repallepravalika@gmail.com", "Pr@v@lik@1")

])

def test_login(driver, username, password):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.login(username, password)