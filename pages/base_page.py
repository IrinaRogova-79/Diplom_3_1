from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
    
    @allure.step("Открыть страницу {url}")
    def open_page(self, url):
        self.driver.get(url)
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    
    @allure.step("Найти элемент {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    
    @allure.step("Найти все элементы {locator}")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    @allure.step("Найти все элементы по XPATH")
    def find_elements_by_xpath(self, xpath):
        return self.driver.find_elements(By.XPATH, xpath)
    
    @allure.step("Найти элемент по XPATH")
    def find_element_by_xpath(self, xpath):
        return self.driver.find_element(By.XPATH, xpath)
    
    @allure.step("Кликнуть на элемент {locator}")
    def click_element(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except:
            element = self.find_element(locator)
            self.execute_script("arguments[0].click();", element)
    
    @allure.step("Кликнуть на элемент по XPATH")
    def click_element_by_xpath(self, xpath):
        element = self.driver.find_element(By.XPATH, xpath)
        self.execute_script("arguments[0].click();", element)
    
    @allure.step("Ввести текст в поле {locator}: {text}")
    def input_text(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)
    
    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.find_element(locator).text
    
    @allure.step("Получить текст элемента по XPATH")
    def get_text_by_xpath(self, xpath):
        return self.driver.find_element(By.XPATH, xpath).text
    
    @allure.step("Дождаться видимости элемента {locator}")
    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    @allure.step("Проверить, что элемент видим {locator}")
    def is_element_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)) is not None
        except TimeoutException:
            return False
    
    @allure.step("Проверить, что элемент присутствует в DOM {locator}")
    def is_element_present(self, locator):
        try:
            return self.wait.until(EC.presence_of_element_located(locator)) is not None
        except TimeoutException:
            return False
    
    @allure.step("Дождаться, что элемент станет невидимым {locator}")
    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Выполнить скрипт JavaScript")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
    
    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    @allure.step("Проверить, что элемент виден")
    def is_element_displayed(self, element):
        return element.is_displayed()
    
    @allure.step("Получить атрибут элемента")
    def get_attribute(self, element, attribute):
        return element.get_attribute(attribute)
    
    @allure.step("Выполнить drag-and-drop")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()
    
    @allure.step("Нажать ESC")
    def press_escape(self):
        from selenium.webdriver.common.keys import Keys
        self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
    
    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.driver.refresh()
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    
    @allure.step("Получить название браузера")
    def get_browser_name(self):
        return self.driver.capabilities["browserName"].lower()
    
    @allure.step("Найти дочерний элемент")
    def find_child_element(self, parent, locator):
        return parent.find_element(*locator)
    
    @allure.step("Найти дочерние элементы")
    def find_child_elements(self, parent, locator):
        return parent.find_elements(*locator)

        # ========== НОВЫЕ МЕТОДЫ ДЛЯ РАБОТЫ С ЗАКАЗАМИ ==========

    @allure.step("Дождаться видимости модального окна заказа")
    def wait_for_order_modal(self):
        """Ожидать появления модального окна заказа"""
        from locators import OrderModalLocators
        return self.wait.until(EC.visibility_of_element_located(OrderModalLocators.MODAL))

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        """Получить номер заказа из модального окна"""
        from locators import OrderModalLocators
        element = self.wait.until(EC.visibility_of_element_located(OrderModalLocators.ORDER_NUMBER))
        return element.text

    @allure.step("Дождаться появления заказов в истории")
    def wait_for_history_orders(self, timeout=20):
        """Ожидать появления заказов в истории"""
        from locators import OrderHistoryLocators
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(OrderHistoryLocators.HISTORY_ORDERS))

    @allure.step("Получить количество заказов в истории")
    def get_history_orders_count(self):
        """Получить количество заказов в истории"""
        from locators import OrderHistoryLocators
        elements = self.find_elements(OrderHistoryLocators.HISTORY_ORDERS)
        return len(elements)

    @allure.step("Нажать кнопку 'Оформить заказ'")
    def click_checkout_button(self):
        """Нажать кнопку 'Оформить заказ'"""
        from locators import CheckoutLocators
        button = self.wait.until(EC.element_to_be_clickable(CheckoutLocators.CHECKOUT_BUTTON))
        self.execute_script("arguments[0].click();", button)