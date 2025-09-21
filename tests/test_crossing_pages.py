from conftest import driver
from data import Data
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from generator import Person

class TestCrossingPages:
     #проверка перехода с гл. стр. по кнопке "Личный кабинет"
     def test_cross_page_login(self, driver):
         driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
         WebDriverWait(driver, 5)
         assert driver.current_url == Data.STELLARBURGERS_LOGIN

     #проверка перехода с "Личного кабинета" в "Конструктор"
     def test_cross_page_constractor(self, driver):
         driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
         WebDriverWait(driver, 5)
         driver.find_element(*Locators.BUTTON_CONSTRUCTOR).click()
         WebDriverWait(driver, 5)
         assert driver.current_url == Data.STELLARBURGERS_MAIN

     #проверка выхода из аккаунта
     def test_personal_account_exit(self, driver):
         driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
         WebDriverWait(driver, 10)
         driver.find_element(*Locators.EMAIL_LOGIN).send_keys(Person.email)
         driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(Person.password)
         driver.find_element(*Locators.BUTTON_LOGIN).click()
         WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
         driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
         WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON))
         driver.find_element(*Locators.LOGOUT_BUTTON).click()
         log_out = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.ENTER_HEADER))
         assert log_out.text == "Вход"




