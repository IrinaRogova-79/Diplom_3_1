from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegistrationPageLocators:
    NAME_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    EMAIL_INPUT = (By.XPATH, "(//input[@type='text' and @name='name'])[2]")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @name='Пароль']")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class MainPageLocators:
    PROFILE_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]//a")
    
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    
    BUN_INGREDIENT = (By.XPATH, "//a[contains(@href, 'ingredient')][1]")
    SAUCE_INGREDIENT = (By.XPATH, "//a[contains(@href, 'ingredient')][2]")
    FILLING_INGREDIENT = (By.XPATH, "//a[contains(@href, 'ingredient')][3]")
    
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]")


class ProfilePageLocators:
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    USER_NAME = (By.XPATH, "//p[contains(@class, 'text_type_main-medium')]")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")


class OrderFeedPageLocators:
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время:']/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'orderListReady')]")
    ORDER_NUMBER_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'orderListReady')]//li[1]")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    PROFILE_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]")


class IngredientModalLocators:
    # Модальное окно (открытое)
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    # Крестик - ищем внутри открытого модального окна
    CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button//*[name()='path']")
    # Название ингредиента
    INGREDIENT_NAME = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")
    # Состав ингредиента
    INGREDIENT_COMPOSITION = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//ul[contains(@class, 'NutritionalValues')]")
    # Overlay для закрытия (на случай, если понадобится)
    OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")

    # В файле locators.py добавить в класс OrderFeedPageLocators или создать новый класс

class OrderModalLocators:
    # Открытое модальное окно заказа
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    
    # Крестик - ищем внутри открытого модального окна заказа
    CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button//*[name()='path']")
    
    # Номер заказа в модальном окне
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'text_type_digits-large')]")
    
    # Overlay (затемненная область)
    OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")

    # ========== НОВЫЕ ЛОКАТОРЫ ДЛЯ ТЕСТОВ ==========

class OrderModalLocators:
    """Локаторы для модального окна заказа"""
    # Открытое модальное окно заказа
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    
    # Крестик - ищем внутри открытого модального окна заказа
    CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button//*[name()='path']")
    
    # Номер заказа в модальном окне
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'text_type_digits-large')]")
    
    # Overlay (затемненная область)
    OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")


class OrderHistoryLocators:
    """Локаторы для истории заказов"""
    # Элементы истории заказов
    HISTORY_ORDERS = (By.XPATH, "//div[contains(@class, 'OrderHistory_order')]")


class CheckoutLocators:
    """Локаторы для оформления заказа"""
    # Кнопка "Оформить заказ"
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    
    # Модальное окно заказа (открытое)
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    
    # Номер заказа в модальном окне
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'text_type_digits-large')]")