import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    """Добавляем параметр --language в командную строку"""
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Choose language for browser: es, fr, ru, etc."
    )


@pytest.fixture(scope="function")
def browser(request):
    """Фикстура для создания браузера с указанным языком"""
    # Получаем значение параметра --language
    user_language = request.config.getoption("language")
    
    # Настраиваем опции Chrome
    options = Options()
    
    # Устанавливаем язык браузера через experimental options
    options.add_experimental_option(
        'prefs', 
        {
            'intl.accept_languages': user_language
        }
    )
    
    # Можно добавить дополнительные опции для лучшей видимости
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    print(f"\nStarting Chrome with language: {user_language}")
    browser = webdriver.Chrome(options=options)
    
    # Ждем готовности браузера
    browser.implicitly_wait(10)
    
    yield browser
    
    # Закрываем браузер после теста
    print("\nClosing browser...")
    browser.quit()


@pytest.fixture(scope="session")
def language(request):
    """Фикстура, возвращающая текущий язык для использования в тестах"""
    return request.config.getoption("language")