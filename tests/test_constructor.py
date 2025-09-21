from conftest import driver
from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Test_Constructor_Crossing:
    def test_buns_cross(self, driver):
        driver.find_element(*Locators.SAUCES_SPAN).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.SAUCES_SPAN))
        driver.find_element(*Locators.BUNS_SPAN)
        buns_span = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.BUNS_SPAN))

        assert buns_span.text == "Булки"

    def test_sauces_cross(self, driver):
        driver.find_element(*Locators.SAUCES_SPAN).click()
        sauces_span = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.SAUCES_SPAN))

        assert sauces_span.text == "Соусы"

    def test_fillings_cross(self, driver):
        driver.find_element(*Locators.FILLINGS_SPAN).click()
        fillings_span = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.FILLINGS_SPAN))

        assert fillings_span.text == "Начинки"
