from pages.base_page import BasePage
from locators import ProfilePageLocators
from data import Urls
import allure


class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ProfilePageLocators()
    
    @allure.step("Открыть страницу профиля")
    def open_profile_page(self):
        self.open_page(Urls.PROFILE_URL)
    
    @allure.step("Перейти в историю заказов")
    def go_to_order_history(self):
        self.click_element(self.locators.ORDER_HISTORY_LINK)
    
    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click_element(self.locators.LOGOUT_BUTTON)
    
    @allure.step("Перейти в конструктор из профиля")
    def go_to_constructor_from_profile(self):
        self.click_element(self.locators.CONSTRUCTOR_BUTTON)
    
    @allure.step("Перейти в ленту заказов из профиля")
    def go_to_order_feed_from_profile(self):
        self.click_element(self.locators.ORDER_FEED_BUTTON)
    
    @allure.step("Получить имя пользователя")
    def get_user_name(self):
        return self.get_text(self.locators.USER_NAME)

        # ========== НОВЫЕ МЕТОДЫ ДЛЯ РАБОТЫ С ИСТОРИЕЙ ==========

    @allure.step("Перейти в историю заказов и дождаться заказов")
    def go_to_order_history_and_wait(self):
        """Перейти в историю заказов и дождаться появления заказов"""
        self.go_to_order_history()
        return self.wait_for_history_orders()

    @allure.step("Проверить, что в истории есть заказы")
    def has_orders_in_history(self):
        """Проверить, что в истории есть хотя бы один заказ"""
        orders = self.go_to_order_history_and_wait()
        return len(orders) > 0