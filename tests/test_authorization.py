from conftest import driver
from data import Data
from generator import RandomGenerate, Person
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestAuthorization:
    #вход по кнопке «Войти в аккаунт» на главной,
    def test_enter_login_account_button(self, driver):

        driver.find_element(*Locators.BUTTON_ACCOUNT_ENTER).click()
        driver.get(Data.STELLARBURGERS_LOGIN)
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.EMAIL_LOGIN).send_keys(Person.email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(Person.password)
        driver.find_element(*Locators.BUTTON_LOGIN).click()
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))

        assert order_button.text == 'Оформить заказ'
    #вход через кнопку «Личный кабинет»
    def test_enter_button_personal_account(self, driver):

        driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
        driver.get(Data.STELLARBURGERS_LOGIN)
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.EMAIL_LOGIN).send_keys(Person.email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(Person.password)
        driver.find_element(*Locators.BUTTON_LOGIN).click()
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))

        assert order_button.text == 'Оформить заказ'
    #вход через кнопку в форме регистрации
    def test_button_enter_login_page(self, driver):

        driver.get(Data.STELLARBURGERS_REGISTRATION)
        driver.find_element(*Locators.LINK_LOGIN_REGISTRATION_FORM).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.EMAIL_LOGIN).send_keys(Person.email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(Person.password)
        driver.find_element(*Locators.BUTTON_LOGIN).click()
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))

        assert order_button.text == 'Оформить заказ'

    #вход через кнопку в форме восстановления пароля
    def test_button_enter_password_recovery(self, driver):

        driver.find_element(*Locators.BUTTON_PERSONAL_ACCOUNT).click()
        WebDriverWait(driver, 3)
        driver.find_element(*Locators.LINK_FORGOT_PASSWORD).click()
        WebDriverWait(driver, 3)
        driver.find_element(*Locators.LINK_LOGIN_PASSWORD_RECOVERY).click()
        WebDriverWait(driver, 5)
        driver.find_element(*Locators.EMAIL_LOGIN).send_keys(Person.email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(Person.password)
        driver.find_element(*Locators.BUTTON_LOGIN).click()
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))

        assert order_button.text == 'Оформить заказ'

