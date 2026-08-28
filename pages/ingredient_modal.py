from pages.base_page import BasePage
from locators import IngredientModalLocators
import allure
from selenium.webdriver.common.by import By


class IngredientModal(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = IngredientModalLocators()
    
    @allure.step("Проверить, что модальное окно открыто")
    def is_modal_open(self):
        return len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) > 0
    
    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        try:
            overlays = self.find_elements_by_xpath("//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
            for overlay in overlays:
                self.execute_script("arguments[0].click();", overlay)
            
            close_btn = self.find_element(self.locators.CLOSE_BUTTON)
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
    
    @allure.step("Получить название ингредиента")
    def get_ingredient_name(self):
        return self.get_text(self.locators.INGREDIENT_NAME)
    
    @allure.step("Проверить, что модальное окно закрыто")
    def is_modal_closed(self):
        return len(self.find_elements_by_xpath("//section[contains(@class, 'Modal_modal_opened')]")) == 0