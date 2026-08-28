from pages.base_page import BasePage
from locators import LoginPageLocators
from data import Urls
import allure


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LoginPageLocators()
    
    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open_page(Urls.LOGIN_URL)
    
    @allure.step("Войти в систему")
    def login(self, email, password):
        self.input_text(self.locators.EMAIL_INPUT, email)
        self.input_text(self.locators.PASSWORD_INPUT, password)
        self.click_element(self.locators.LOGIN_BUTTON)
    
    @allure.step("Перейти на страницу регистрации")
    def go_to_registration(self):
        self.click_element(self.locators.REGISTER_LINK)
    
    @allure.step("Перейти на страницу восстановления пароля")
    def go_to_forgot_password(self):
        self.click_element(self.locators.FORGOT_PASSWORD_LINK)