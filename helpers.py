import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.step("Авторизация пользователя")
def login_user(driver, user_data):
    """Авторизует пользователя и переходит на главную"""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user_data["email"], user_data["password"])
    
    wait = WebDriverWait(driver, 15)
    wait.until(lambda d: "/" in d.current_url and "login" not in d.current_url)
    
    main_page = MainPage(driver)
    main_page.open_main_page()
    
    wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
    
    return main_page


@allure.step("Регистрация и авторизация пользователя")
def register_and_login(driver, user_data):
    """Использует уже созданного через API пользователя"""
    return login_user(driver, user_data)