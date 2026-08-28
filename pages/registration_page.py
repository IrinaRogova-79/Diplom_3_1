from pages.base_page import BasePage
from locators import RegistrationPageLocators
from data import Urls
import allure


class RegistrationPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RegistrationPageLocators()
    
    @allure.step("Открыть страницу регистрации")
    def open_registration_page(self):
        self.open_page(Urls.REGISTER_URL)
    
    @allure.step("Зарегистрировать нового пользователя")
    def register_user(self, name, email, password):
        self.input_text(self.locators.NAME_INPUT, name)
        self.input_text(self.locators.EMAIL_INPUT, email)
        self.input_text(self.locators.PASSWORD_INPUT, password)
        self.click_element(self.locators.REGISTER_BUTTON)
    
    @allure.step("Перейти на страницу логина")
    def go_to_login(self):
        self.click_element(self.locators.LOGIN_LINK)