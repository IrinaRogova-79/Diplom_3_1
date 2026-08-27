from pages.base_page import BasePage
from locators import OrderFeedPageLocators
from data import Urls
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderFeedPageLocators()
    
    @allure.step("Открыть страницу ленты заказов")
    def open_order_feed_page(self):
        self.open_page(Urls.ORDER_FEED_URL)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Лента заказов']")))
    
    @allure.step("Получить счетчик выполненных заказов за всё время")
    def get_total_orders_count(self):
        try:
            element = self.wait.until(EC.presence_of_element_located(self.locators.TOTAL_ORDERS_COUNTER))
            return int(element.text) if element.text else 0
        except:
            elements = self.find_elements_by_xpath("//p[contains(@class, 'text_type_digits-large')]")
            if len(elements) >= 1:
                return int(elements[0].text) if elements[0].text else 0
            return 0
    
    @allure.step("Получить счетчик выполненных заказов за сегодня")
    def get_today_orders_count(self):
        try:
            element = self.wait.until(EC.presence_of_element_located(self.locators.TODAY_ORDERS_COUNTER))
            return int(element.text) if element.text else 0
        except:
            elements = self.find_elements_by_xpath("//p[contains(@class, 'text_type_digits-large')]")
            if len(elements) >= 2:
                return int(elements[1].text) if elements[1].text else 0
            return 0
    
    @allure.step("Получить номер текущего заказа в работе")
    def get_order_number_in_progress(self):
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//ul[contains(@class, 'orderListReady')]//li")))
            element = self.find_element(self.locators.ORDER_NUMBER_IN_PROGRESS)
            return element.text if element.text else ""
        except:
            return ""
    
    @allure.step("Перейти в конструктор из ленты заказов")
    def go_to_constructor_from_feed(self):
        self.click_element(self.locators.CONSTRUCTOR_BUTTON)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
    
    @allure.step("Перейти в личный кабинет из ленты заказов")
    def go_to_profile_from_feed(self):
        self.click_element(self.locators.PROFILE_BUTTON)