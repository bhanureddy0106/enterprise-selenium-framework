from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.config import GRID_URL

def get_driver():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        # command_executor=GRID_URL,
        options=options
    )

    return driver