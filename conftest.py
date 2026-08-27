import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from api_helpers import StellarBurgersAPI


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")


@pytest.fixture(scope="function")
def driver(request):
    """Фикстура для запуска браузера"""
    browser = request.config.getoption("--browser")
    
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--window-size=1920,1080")
        options.set_preference("dom.webdriver.enabled", True)
        options.set_preference("useAutomationExtension", False)
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        
    else:
        raise ValueError(f"Browser {browser} not supported")
    
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()


@pytest.fixture(scope="function")
def user_data():
    """Создает нового пользователя через API перед тестом и удаляет после"""
    user = StellarBurgersAPI.generate_user_data()
    
    response = StellarBurgersAPI.create_user(
        user["email"],
        user["password"],
        user["name"]
    )
    
    access_token = response.get("accessToken")
    
    yield user
    
    if access_token:
        StellarBurgersAPI.delete_user(access_token)


@pytest.fixture(scope="function")
def generate_user_data(user_data):
    """Для обратной совместимости"""
    return user_data


@pytest.fixture(scope="function")
def existing_user():
    """Существующий пользователь для тестов с заказами"""
    return {
        "email": "test_testov_13_450@yandex.ru",
        "password": "4GmvMauTw9",
        "name": "Test Testov"
    }