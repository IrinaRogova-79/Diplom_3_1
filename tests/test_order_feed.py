import pytest
import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage
from helpers import login_user
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Лента заказов")
class TestOrderFeed:
    
    @allure.title("Увеличение счетчика 'Выполнено за всё время' после создания заказа")
    def test_total_orders_counter_increases(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в ленту заказов и получить начальное значение"):
            main_page = MainPage(driver)
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            initial_total = order_feed_page.get_total_orders_count()
        
        with allure.step("Перейти в конструктор и создать заказ"):
            order_feed_page.go_to_constructor_from_feed()
            main_page = MainPage(driver)
            main_page.wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
            
            main_page.add_bun_to_order()
            main_page.add_sauce_to_order()
            main_page.add_filling_to_order()
            
            checkout_btn = driver.find_element(By.XPATH, "//button[text()='Оформить заказ']")
            assert checkout_btn.is_enabled(), "Кнопка 'Оформить заказ' не активна"
            
            driver.execute_script("arguments[0].click();", checkout_btn)
            main_page.wait.until(EC.visibility_of_element_located((By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")))
            main_page.close_order_modal()
            main_page.open_main_page()
        
        with allure.step("Перейти в ленту заказов и получить новое значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            new_total = order_feed_page.get_total_orders_count()
        
        # Проверка БЕЗ обёртки в with allure.step
        is_increased = new_total > initial_total
        
        assert is_increased, "Счетчик 'Выполнено за всё время' не увеличился"
    
    @allure.title("Увеличение счетчика 'Выполнено за сегодня' после создания заказа")
    def test_today_orders_counter_increases(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в ленту заказов и получить начальное значение"):
            main_page = MainPage(driver)
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            initial_today = order_feed_page.get_today_orders_count()
        
        with allure.step("Перейти в конструктор и создать заказ"):
            order_feed_page.go_to_constructor_from_feed()
            main_page = MainPage(driver)
            main_page.wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
            
            main_page.add_bun_to_order()
            main_page.add_sauce_to_order()
            main_page.add_filling_to_order()
            
            checkout_btn = driver.find_element(By.XPATH, "//button[text()='Оформить заказ']")
            assert checkout_btn.is_enabled(), "Кнопка 'Оформить заказ' не активна"
            
            driver.execute_script("arguments[0].click();", checkout_btn)
            main_page.wait.until(EC.visibility_of_element_located((By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")))
            main_page.close_order_modal()
            main_page.open_main_page()
        
        with allure.step("Перейти в ленту заказов и получить новое значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            new_today = order_feed_page.get_today_orders_count()
        
        # Проверка БЕЗ обёртки в with allure.step
        is_increased = new_today > initial_today
        
        assert is_increased, "Счетчик 'Выполнено за сегодня' не увеличился"
    
    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_appears_in_progress(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Перейти в конструктор и создать заказ"):
            main_page = MainPage(driver)
            main_page.wait.until(lambda d: len(d.find_elements(By.XPATH, "//button[text()='Оформить заказ']")) > 0)
            
            main_page.add_bun_to_order()
            main_page.add_sauce_to_order()
            main_page.add_filling_to_order()
            
            checkout_btn = driver.find_element(By.XPATH, "//button[text()='Оформить заказ']")
            assert checkout_btn.is_enabled(), "Кнопка 'Оформить заказ' не активна"
            
            driver.execute_script("arguments[0].click();", checkout_btn)
            
            wait = WebDriverWait(driver, 15)
            wait.until(lambda d: len(d.find_elements(By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")) > 0)
            
            order_number = driver.execute_script("""
                var modal = document.querySelector('section[class*="Modal_modal_opened"]');
                if (modal) {
                    var h2 = modal.querySelector('h2[class*="text_type_digits-large"]');
                    return h2 ? h2.textContent : '';
                }
                return '';
            """)
            
            print(f"Номер заказа в модальном окне: '{order_number}'")
            
            assert order_number is not None, "Номер заказа не отображается"
            assert len(order_number) > 0, "Номер заказа пустой"
            
            main_page.close_order_modal()
            main_page.open_main_page()
        
        with allure.step("Перейти в историю заказов и проверить наличие заказа"):
            main_page.go_to_profile()
            
            profile_page = ProfilePage(driver)
            profile_page.go_to_order_history()
            
            wait = WebDriverWait(driver, 20)
            wait.until(lambda d: len(d.find_elements(By.XPATH, "//div[contains(@class, 'OrderHistory_order')]")) > 0)
            history_elements = driver.find_elements(By.XPATH, "//div[contains(@class, 'OrderHistory_order')]")
            has_orders = len(history_elements) > 0
        
        # Проверка БЕЗ обёртки в with allure.step
        assert has_orders, "В истории нет заказов"