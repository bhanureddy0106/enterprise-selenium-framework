# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
# from selenium.webdriver.support import expected_conditions as EC


# class UsersPage(BasePage):

#     # Sidebar Users menu
#     users_menu = (By.XPATH, "//a[contains(@href,'users')]")

#     # Add New User button (top right)
#     add_user_button = (By.XPATH, "//button[contains(text(),'Add New User')]")

#     # Table rows
#     user_rows = (By.XPATH, "//tbody/tr")

#     # Form fields
#     name_input = (By.XPATH, "//input[@placeholder='Enter name']")
#     email_input = (By.XPATH, "//input[@placeholder='Enter email']")
#     age_input = (By.XPATH, "//input[@placeholder='Enter age']")
#     password_input = (By.XPATH, "//input[@placeholder='Enter password']")

#     create_user_button = (By.XPATH, "//button[contains(text(),'Create User')]")

#     def open_users_page(self):
#         self.click(self.users_menu)

#     def click_add_user(self):
#         self.click(self.add_user_button)

#     def create_user(self, name, email, age, password):
#         self.type(self.name_input, name)
#         self.type(self.email_input, email)
#         self.type(self.age_input, age)
#         self.type(self.password_input, password)
#         self.click(self.create_user_button)

#     def get_user_list(self):
#         rows = self.wait.until(
#             EC.presence_of_all_elements_located(self.user_rows)
#         )
#         return rows
    
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC



class UsersPage(BasePage):

    users_menu = (By.XPATH, "//a[contains(@href,'users')]")

    add_user_button = (By.XPATH, "//button[contains(text(),'Add New User')]")

    name_input = (By.XPATH, "//input[@type='text']")
    email_input = (By.XPATH, "//input[@type='email']")
    age_input = (By.XPATH, "//input[@type='number']")
    password_input = (By.XPATH, "//input[@type='password']")

    create_user_button = (By.XPATH, "//button[contains(text(),'Create User')]")

    user_rows = (By.XPATH, "//table/tbody/tr")

    def open_users_page(self):
        self.click(self.users_menu)

    def click_add_user(self):
        self.click(self.add_user_button)

    def create_user(self, name, email, age, password):

        self.type(self.name_input, name)
        self.type(self.email_input, email)
        self.type(self.age_input, age)
        self.type(self.password_input, password)

        self.click(self.create_user_button)

    def get_user_list(self):
        rows = self.wait.until(
            EC.presence_of_all_elements_located(self.user_rows)
        )
        return rows