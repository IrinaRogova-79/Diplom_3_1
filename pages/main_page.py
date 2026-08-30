from pages.base_page import BasePage
from locators import MainPageLocators
from data import Urls
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_page(Urls.BASE_URL)
        self.wait.until(lambda d: len(self.find_elements_by_xpath("//button[text()='Войти в аккаунт']")) > 0 or 
                        len(self.find_elements_by_xpath("//a[contains(@href, '/account')]")) > 0)
    
    @allure.step("Перейти в личный кабинет")
    def go_to_profile(self):
        self.click_element(self.locators.PROFILE_BUTTON)
    
    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        self.click_element(self.locators.CONSTRUCTOR_BUTTON)
    
    @allure.step("Перейти в ленту заказов")
    def go_to_order_feed(self):
        self._close_modal_if_open()
        self.click_element(self.locators.ORDER_FEED_BUTTON)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Лента заказов']")))
    
    @allure.step("Закрыть модальное окно, если открыто")
    def _close_modal_if_open(self):
        try:
            close_btn = self.find_element_by_xpath("//button[contains(@class, 'Modal_modal__close')]")
            self.execute_script("arguments[0].click();", close_btn)
            self.wait.until(EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")))
        except:
            pass
    
    @allure.step("Кликнуть на ингредиент по типу")
    def click_ingredient_by_type(self, ingredient_type):
        if ingredient_type == "bun":
            self.click_bun_ingredient()
        elif ingredient_type == "sauce":
            self.click_sauce_ingredient()
        else:
            self.click_filling_ingredient()
    
    @allure.step("Кликнуть на ингредиент - булка")
    def click_bun_ingredient(self):
        element = self.wait.until(EC.element_to_be_clickable(self.locators.BUN_INGREDIENT))
        self.execute_script("arguments[0].click();", element)
        self.wait.until(lambda d: len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) > 0)
    
    @allure.step("Кликнуть на ингредиент - соус")
    def click_sauce_ingredient(self):
        element = self.wait.until(EC.element_to_be_clickable(self.locators.SAUCE_INGREDIENT))
        self.execute_script("arguments[0].click();", element)
        self.wait.until(lambda d: len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) > 0)
    
    @allure.step("Кликнуть на ингредиент - начинка")
    def click_filling_ingredient(self):
        element = self.wait.until(EC.element_to_be_clickable(self.locators.FILLING_INGREDIENT))
        self.execute_script("arguments[0].click();", element)
        self.wait.until(lambda d: len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) > 0)
    
    @allure.step("Получить локатор ингредиента по типу")
    def get_ingredient_locator_by_type(self, ingredient_type):
        if ingredient_type == "bun":
            return self.locators.BUN_INGREDIENT
        elif ingredient_type == "sauce":
            return self.locators.SAUCE_INGREDIENT
        else:
            return self.locators.FILLING_INGREDIENT
    
    @allure.step("Добавить ингредиент в заказ через drag-and-drop")
    def add_ingredient_to_order(self, ingredient_locator):
        ingredient = self.wait.until(EC.presence_of_element_located(ingredient_locator))
        constructor = self.find_element_by_xpath("//section[contains(@class, 'BurgerConstructor_basket')]")
        
        self.scroll_to_element(ingredient)
        self.wait.until(lambda d: self.is_element_displayed(ingredient))
        
        self._close_modal_if_open()
        
        if "firefox" in self.get_browser_name():
            self._drag_and_drop_js(ingredient, constructor)
        else:
            actions = ActionChains(self.driver)
            actions.drag_and_drop(ingredient, constructor).perform()
        
        self.wait.until(lambda d: len(self.find_elements_by_xpath("//p[contains(@class, 'counter_counter__num') and text()!='0']")) > 0)
    
    @allure.step("Добавить булку в заказ")
    def add_bun_to_order(self):
        self.add_ingredient_to_order(self.locators.BUN_INGREDIENT)
    
    @allure.step("Добавить соус в заказ")
    def add_sauce_to_order(self):
        self.add_ingredient_to_order(self.locators.SAUCE_INGREDIENT)
    
    @allure.step("Добавить начинку в заказ")
    def add_filling_to_order(self):
        self.add_ingredient_to_order(self.locators.FILLING_INGREDIENT)
    
    @allure.step("Drag-and-drop через JavaScript для Firefox")
    def _drag_and_drop_js(self, source, target):
        js_code = """
            function simulateDragDrop(sourceNode, destinationNode) {
                var dataTransfer = new DataTransfer();
                
                var dragStartEvent = new DragEvent('dragstart', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragStartEvent);
                
                var rect = destinationNode.getBoundingClientRect();
                var x = rect.left + rect.width / 2;
                var y = rect.top + rect.height / 2;
                
                var dragOverEvent = new DragEvent('dragover', {
                    bubbles: true,
                    cancelable: true,
                    clientX: x,
                    clientY: y,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dragOverEvent);
                
                var dropEvent = new DragEvent('drop', {
                    bubbles: true,
                    cancelable: true,
                    clientX: x,
                    clientY: y,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dropEvent);
                
                var dragEndEvent = new DragEvent('dragend', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragEndEvent);
            }
            
            var source = arguments[0];
            var target = arguments[1];
            simulateDragDrop(source, target);
        """
        self.execute_script(js_code, source, target)
    
    @allure.step("Получить счетчик ингредиента")
    def get_ingredient_counter(self, ingredient_index):
        try:
            self.wait.until(lambda d: len(self.find_elements_by_xpath("//p[contains(@class, 'counter_counter__num')]")) > 0)
            
            if ingredient_index == 3:
                counter_elements = self.find_elements_by_xpath("/html/body/div/div/main/section[1]/div[2]/ul[2]/a[3]/div[1]/p")
                if counter_elements and counter_elements[0].text:
                    return int(counter_elements[0].text)
            
            ingredient = self.find_element_by_xpath(f"(//a[contains(@href, 'ingredient')])[{ingredient_index}]")
            
            counter_elements = self.find_child_elements(ingredient, (By.XPATH, ".//div[1]//p[contains(@class, 'counter_counter__num')]"))
            
            if not counter_elements:
                counter_elements = self.find_child_elements(ingredient, (By.XPATH, ".//div[2]//p[contains(@class, 'counter_counter__num')]"))
            
            if not counter_elements:
                counter_elements = self.find_child_elements(ingredient, (By.XPATH, ".//div//p[contains(@class, 'counter_counter__num')]"))
            
            if not counter_elements:
                counter_elements = self.find_child_elements(ingredient, (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]"))
            
            if counter_elements and counter_elements[0].text:
                return int(counter_elements[0].text)
            
            return 0
        except Exception:
            return 0
    
    @allure.step("Нажать кнопку 'Оформить заказ'")
    def checkout_order(self):
        self.click_element(self.locators.CHECKOUT_BUTTON)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//h2")))
    
    @allure.step("Закрыть модальное окно после оформления заказа")
    def close_order_modal(self):
        try:
            overlays = self.find_elements_by_xpath("//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
            for overlay in overlays:
                self.execute_script("arguments[0].click();", overlay)
            
            close_btn = self.find_element_by_xpath("//section[contains(@class, 'Modal_modal_opened')]//button//*[name()='path']")
            parent_button = close_btn.find_element(By.XPATH, "..")
            self.execute_script("arguments[0].click();", parent_button)
            self.wait.until(lambda d: len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) == 0)
        except:
            self.execute_script("""
                var modals = document.querySelectorAll('section[class*="Modal_modal_opened"]');
                modals.forEach(function(modal) {
                    modal.style.display = 'none';
                });
                var overlays = document.querySelectorAll('div[class*="Modal_modal_overlay"]');
                overlays.forEach(function(overlay) {
                    overlay.style.display = 'none';
                });
            """)
            self.wait.until(lambda d: len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) == 0)

            # ========== НОВЫЕ МЕТОДЫ ДЛЯ СОЗДАНИЯ ЗАКАЗА ==========

    @allure.step("Создать заказ с булкой, соусом и начинкой")
    def create_full_order(self):
        """Создать заказ: булка + соус + начинка"""
        self.add_bun_to_order()
        self.add_sauce_to_order()
        self.add_filling_to_order()

    @allure.step("Оформить заказ и получить номер")
    def create_order_and_get_number(self):
        """Оформить заказ и вернуть номер заказа из модального окна"""
        self.create_full_order()
        
        # Нажать кнопку "Оформить заказ"
        self.click_checkout_button()
        
        # Дождаться появления модального окна
        self.wait_for_order_modal()
        
        # Получить номер заказа
        order_number = self.get_order_number_from_modal()
        
        # Закрыть модальное окно
        self.close_order_modal()
        self.open_main_page()
        
        return order_number

    @allure.step("Проверить, что кнопка 'Оформить заказ' активна")
    def is_checkout_button_enabled(self):
        """Проверить, что кнопка 'Оформить заказ' активна"""
        from locators import CheckoutLocators
        button = self.find_element(CheckoutLocators.CHECKOUT_BUTTON)
        return button.is_enabled()

    @allure.step("Дождаться появления кнопки 'Оформить заказ'")
    def wait_for_checkout_button(self):
        """Ожидать появления кнопки 'Оформить заказ'"""
        from locators import CheckoutLocators
        self.wait.until(EC.visibility_of_element_located(CheckoutLocators.CHECKOUT_BUTTON))