from selenium.webdriver.common.by import By


class Locators:
    #локаторы входа в личный кабинет
    #личный кабинет
    BUTTON_PERSONAL_ACCOUNT = (By.XPATH, "//p[contains(@class,'AppHeader_header__linkText') and text()='Личный Кабинет']")
    BUTTON_ACCOUNT_ENTER = (By.XPATH, "//button[text()='Войти в аккаунт']") #кнопка на гл.стр. сайта "Войти в аккаунт"
    EMAIL_LOGIN = (By.XPATH, "//input[@name='name']")
    PASSWORD_LOGIN = (By.XPATH, "//input[@name='Пароль']")
    BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ENTER_HEADER = (By.XPATH, "//h2[text()='Вход']")

    #кнопка "Войти в аккаунт"
    BUTTON_LOGIN_iN_ACCOUNT = (By.XPATH, "//button[text()='Войти']") #кнопка "Войти" на стр.login

    #ссылка "Войти" со страницы регистрации
    LINK_LOGIN_REGISTRATION_FORM = (By.XPATH, "//a[contains(@class,'Auth_link') and (text())='Войти']")

    #ссылка "Войти" со страницы восстановления пароля
    LINK_LOGIN_PASSWORD_RECOVERY = (By.XPATH, "//a[text()='Войти']")

    #ссылка со страницы входа в Личный кабинет на восстановления пароля
    LINK_FORGOT_PASSWORD = (By.XPATH, "//a[contains(@class,'Auth_link') and (text())='Восстановить пароль']")


    #локаторы регистрации
    BUTTON_REGISTRATION_URL = (By.XPATH, "//a[(text())='Зарегистрироваться']")
    BUTTON_REGISTRATION_NAME = (By.XPATH, "//label[text()='Имя']/../input")
    BUTTON_REGISTRATION_EMAIL = (By.XPATH, "//label[text()='Email']/../input")
    BUTTON_REGISTRATION_PASSWORD = (By.XPATH, "//input[@type='password']")
    BUTTON_REGISTRATION_LOGIN = (By.XPATH, "//button[text()='Зарегистрироваться']")
    INCORRECT_PASSWORD =(By.XPATH, "//p[text()='Некорректный пароль']")

    #локаторы перехода
    BUTTON_CONSTRUCTOR = (By.XPATH, "//p[contains(@class,'AppHeader_header__linkText') and (text())='Конструктор']")
    BUTTON_STELLAR_BURGERS_ICON = (By.XPATH, "//div[contains(@class,'AppHeader_header__logo__2D0X2')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class,'Account_button__14Yp3') and (text())='Выход']")

    #локаторы раздела конструктор
    #булки
    BUNS_SPAN = (By.XPATH, "//span[contains(@class,'text_type_main-default') and (text())='Булки']")
    #соусы
    SAUCES_SPAN = (By.XPATH, "//span[contains(@class,'text_type_main-default') and (text())='Соусы']")
    #начинки
    FILLINGS_SPAN = (By.XPATH, "//span[contains(@class,'text_type_main-default') and (text())='Начинки']")







