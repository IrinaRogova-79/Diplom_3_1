import pytest
import allure
from pages.main_page import MainPage
from pages.ingredient_modal import IngredientModal
from helpers import login_user
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Работа с ингредиентами")
class TestIngredients:
    
    @pytest.mark.parametrize("ingredient_type", ["bun", "sauce", "filling"])
    @allure.title("Открытие модального окна при клике на ингредиент")
    def test_ingredient_modal_opens(self, driver, existing_user, ingredient_type):
        login_user(driver, existing_user)
        
        with allure.step(f"Кликнуть на ингредиент типа {ingredient_type}"):
            main_page = MainPage(driver)
            main_page.click_ingredient_by_type(ingredient_type)
        
        with allure.step("Проверить, что модальное окно открылось"):
            modal = IngredientModal(driver)
            is_open = modal.is_modal_open()
        
        assert is_open, "Модальное окно не открылось"
    
    @allure.title("Закрытие модального окна по крестику")
    def test_ingredient_modal_closes_by_cross(self, driver, existing_user):
        login_user(driver, existing_user)
        
        with allure.step("Кликнуть на ингредиент (булка)"):
            main_page = MainPage(driver)
            main_page.click_bun_ingredient()
        
        with allure.step("Проверить, что модальное окно открылось"):
            modal = IngredientModal(driver)
            is_open = modal.is_modal_open()
        
        assert is_open, "Модальное окно не открылось"
        
        with allure.step("Закрыть модальное окно через крестик"):
            modal.close_modal()
        
        with allure.step("Проверить, что модальное окно закрылось"):
            is_closed = modal.is_modal_closed()
        
        assert is_closed, "Модальное окно не закрылось"
    
    @pytest.mark.parametrize("ingredient_type, ingredient_index", [
        ("sauce", 2),
        ("filling", 3)
    ])
    @allure.title("Увеличение счетчика ингредиента при добавлении в заказ")
    def test_ingredient_counter_increases(self, driver, existing_user, ingredient_type, ingredient_index):
        login_user(driver, existing_user)
        
        main_page = MainPage(driver)
        main_page.wait.until(lambda d: len(d.find_elements(By.XPATH, "//button[text()='Оформить заказ']")) > 0)
        
        main_page.add_bun_to_order()
        
        with allure.step(f"Получить начальное значение счетчика для {ingredient_type}"):
            initial_count = main_page.get_ingredient_counter(ingredient_index)
        
        with allure.step(f"Добавить ингредиент {ingredient_type} в заказ"):
            ingredient_locator = main_page.get_ingredient_locator_by_type(ingredient_type)
            main_page.add_ingredient_to_order(ingredient_locator)
        
        with allure.step(f"Получить новое значение счетчика для {ingredient_type}"):
            new_count = main_page.get_ingredient_counter(ingredient_index)
        
        with allure.step(f"Проверить, что счетчик увеличился"):
            is_increased = new_count > initial_count
        
        assert is_increased, f"Счетчик для {ingredient_type} не увеличился"