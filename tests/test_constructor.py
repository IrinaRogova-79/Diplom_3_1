import pytest
import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from pages.order_feed_page import OrderFeedPage
from helpers import login_user


@allure.feature("Переходы между разделами")
class TestNavigation:
    
    @allure.title("Переход из личного кабинета в конструктор")
    def test_navigation_from_profile_to_constructor(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в личный кабинет"):
            main_page = MainPage(driver)
            main_page.go_to_profile()
            main_page.wait.until(lambda d: "account" in d.current_url)
        
        with allure.step("Нажать кнопку 'Конструктор' в личном кабинете"):
            profile_page = ProfilePage(driver)
            profile_page.go_to_constructor_from_profile()
            main_page = MainPage(driver)
            main_page.wait.until(lambda d: "/" in d.current_url and "account" not in d.current_url)
        
        with allure.step("Проверить, что открылась главная страница"):
            main_page = MainPage(driver)
            is_visible = main_page.is_element_visible(main_page.locators.CHECKOUT_BUTTON)
        
        assert is_visible, "Не удалось перейти в конструктор"
    
    @allure.title("Переход из ленты заказов в конструктор")
    def test_navigation_from_order_feed_to_constructor(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в ленту заказов"):
            main_page = MainPage(driver)
            main_page.go_to_order_feed()
            main_page.wait.until(lambda d: "/feed" in d.current_url)
        
        with allure.step("Нажать кнопку 'Конструктор' в ленте заказов"):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.go_to_constructor_from_feed()
        
        with allure.step("Проверить, что открылась главная страница"):
            main_page = MainPage(driver)
            main_page.wait.until(lambda d: "/" in d.current_url and "feed" not in d.current_url)
            is_visible = main_page.is_element_visible(main_page.locators.CHECKOUT_BUTTON)
        
        assert is_visible, "Не удалось перейти в конструктор"
    
    @allure.title("Переход из личного кабинета в ленту заказов")
    def test_navigation_from_profile_to_order_feed(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в личный кабинет"):
            main_page = MainPage(driver)
            main_page.go_to_profile()
            main_page.wait.until(lambda d: "account" in d.current_url)
        
        with allure.step("Нажать кнопку 'Лента заказов' в личном кабинете"):
            profile_page = ProfilePage(driver)
            profile_page.go_to_order_feed_from_profile()
        
        with allure.step("Проверить, что открылась лента заказов"):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.wait.until(lambda d: "/feed" in d.current_url)
            is_visible = order_feed_page.is_element_visible(order_feed_page.locators.FEED_TITLE)
        
        assert is_visible, "Не удалось перейти в ленту заказов"
    
    @allure.title("Переход из конструктора в ленту заказов")
    def test_navigation_from_constructor_to_order_feed(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Нажать кнопку 'Лента заказов' на главной странице"):
            main_page = MainPage(driver)
            main_page.go_to_order_feed()
        
        with allure.step("Проверить, что открылась лента заказов"):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.wait.until(lambda d: "/feed" in d.current_url)
            is_visible = order_feed_page.is_element_visible(order_feed_page.locators.FEED_TITLE)
        
        assert is_visible, "Не удалось перейти в ленту заказов"