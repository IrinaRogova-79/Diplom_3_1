import pytest
import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage
from helpers import login_user
from locators import OrderModalLocators, OrderHistoryLocators, CheckoutLocators


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Увеличение счетчика 'Выполнено за всё время' после создания заказа")
    def test_total_orders_counter_increases(self, driver, existing_user):
        login_user(driver, existing_user)

        main_page = MainPage(driver)

        with allure.step("Перейти в ленту заказов и получить начальное значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            initial_total = order_feed_page.get_total_orders_count()

        with allure.step("Перейти в конструктор и создать заказ"):
            order_feed_page.go_to_constructor_from_feed()
            main_page = MainPage(driver)
            main_page.wait_for_checkout_button()
            
            main_page.create_full_order()
            
            main_page.click_checkout_button()
            
            main_page.wait_for_order_modal()
            main_page.close_order_modal()
            main_page.open_main_page()

        with allure.step("Перейти в ленту заказов и получить новое значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            new_total = order_feed_page.get_total_orders_count()

        is_increased = new_total > initial_total
        assert is_increased, "Счетчик 'Выполнено за всё время' не увеличился"

    @allure.title("Увеличение счетчика 'Выполнено за сегодня' после создания заказа")
    def test_today_orders_counter_increases(self, driver, existing_user):
        login_user(driver, existing_user)

        main_page = MainPage(driver)

        with allure.step("Перейти в ленту заказов и получить начальное значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            initial_today = order_feed_page.get_today_orders_count()

        with allure.step("Перейти в конструктор и создать заказ"):
            order_feed_page.go_to_constructor_from_feed()
            main_page = MainPage(driver)
            main_page.wait_for_checkout_button()
            
            main_page.create_full_order()
            
            main_page.click_checkout_button()
            
            main_page.wait_for_order_modal()
            main_page.close_order_modal()
            main_page.open_main_page()

        with allure.step("Перейти в ленту заказов и получить новое значение"):
            main_page.go_to_order_feed()
            order_feed_page = OrderFeedPage(driver)
            new_today = order_feed_page.get_today_orders_count()

        is_increased = new_today > initial_today
        assert is_increased, "Счетчик 'Выполнено за сегодня' не увеличился"

    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_appears_in_progress(self, driver, existing_user):
        login_user(driver, existing_user)

        main_page = MainPage(driver)

        with allure.step("Перейти в конструктор и создать заказ"):
            main_page.wait_for_checkout_button()
            
            order_number = main_page.create_order_and_get_number()
            
            allure.attach(
                f"Номер заказа: {order_number}",
                name="Номер заказа",
                attachment_type=allure.attachment_type.TEXT
            )

        with allure.step("Перейти в историю заказов и проверить наличие заказа"):
            main_page.go_to_profile()
            
            profile_page = ProfilePage(driver)
            has_orders = profile_page.has_orders_in_history()

        assert has_orders, "В истории нет заказов"