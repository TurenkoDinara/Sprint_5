
from time import sleep

from conftest import driver
from data import Data
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from generator import RandomGenerate


class TestRegistration:

    def test_registration_successful(self, driver):

        driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.BUTTON_REGISTRATION_URL).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.BUTTON_REGISTRATION_NAME).send_keys(RandomGenerate.user_name)
        driver.find_element(*Locators.BUTTON_REGISTRATION_EMAIL).send_keys(RandomGenerate.email)
        driver.find_element(*Locators.BUTTON_REGISTRATION_PASSWORD).send_keys(RandomGenerate.password)
        driver.find_element(*Locators.BUTTON_REGISTRATION_LOGIN).click()
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.BUTTON_LOGIN_iN_ACCOUNT))
        assert driver.current_url == Data.STELLARBURGERS_LOGIN

    def test_registration_unsuccessful(self, driver):
        driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.BUTTON_REGISTRATION_URL).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.BUTTON_REGISTRATION_NAME).send_keys(RandomGenerate.user_name)
        driver.find_element(*Locators.BUTTON_REGISTRATION_EMAIL).send_keys(RandomGenerate.email)
        driver.find_element(*Locators.BUTTON_REGISTRATION_PASSWORD).send_keys("aaaa")
        driver.find_element(*Locators.BUTTON_REGISTRATION_LOGIN).click()
        incorrect_password = WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.INCORRECT_PASSWORD))
        assert incorrect_password.text == "Некорректный пароль"


