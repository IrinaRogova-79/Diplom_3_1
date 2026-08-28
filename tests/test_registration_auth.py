import pytest
import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from helpers import login_user


@allure.feature("Регистрация и авторизация")
class TestRegistrationAndAuth:
    
    @allure.title("Регистрация нового пользователя и авторизация")
    def test_registration_and_auth(self, driver, user_data):
        login_user(driver, user_data)
        
        with allure.step("Проверить, что авторизация успешна"):
            main_page = MainPage(driver)
            is_visible = main_page.is_element_visible(main_page.locators.PROFILE_BUTTON)
        
        assert is_visible, "Не удалось авторизоваться"
    
    @allure.title("Вход в личный кабинет с главной страницы")
    def test_login_from_main_page(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Кликнуть на 'Личный кабинет' на главной странице"):
            main_page = MainPage(driver)
            main_page.go_to_profile()
        
        with allure.step("Проверить, что открылась страница профиля"):
            main_page.wait.until(lambda d: "account" in d.current_url)
            is_profile = "account" in driver.current_url
        
        assert is_profile, "Не удалось войти в личный кабинет"