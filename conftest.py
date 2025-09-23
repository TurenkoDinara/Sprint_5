import pytest
from selenium import webdriver
from data import Data
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get(Data.STELLARBURGERS_MAIN)
    yield driver
    driver.quit()