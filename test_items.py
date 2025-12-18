import time


def test_add_to_cart_button_is_displayed(browser, language):
    """Проверяем наличие кнопки добавления в корзину на странице товара"""
    
    # Открываем страницу товара
    url = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(url)
    
    # Для ручной проверки языка - раскомментируйте следующую строку
    # time.sleep(30)  # Раскомментируйте для проверки фразы на кнопке
    
    # Ищем кнопку добавления в корзину
    # На этой странице есть несколько вариантов селекторов, выбираем самый надежный
    button_selectors = [
        "button.btn-add-to-basket",  # основной селектор
        ".btn-add-to-basket",        # альтернативный
        "button[type='submit']",     # запасной вариант
        ".btn.btn-lg.btn-primary"    # дополнительный
    ]
    
    # Проверяем каждый селектор, пока не найдем кнопку
    add_to_cart_button = None
    for selector in button_selectors:
        try:
            add_to_cart_button = browser.find_element_by_css_selector(selector)
            if add_to_cart_button.is_displayed():
                print(f"Button found with selector: {selector}")
                break
        except:
            continue
    
    # Проверяем, что кнопка существует и видима
    assert add_to_cart_button is not None, "Add to cart button not found on the page"
    assert add_to_cart_button.is_displayed(), "Add to cart button is not visible"
    
    # Проверяем, что у кнопки есть текст (опционально)
    button_text = add_to_cart_button.text
    print(f"Button text in {language} language: '{button_text}'")
    
    # Проверяем, что кнопка кликабельна (опционально)
    assert add_to_cart_button.is_enabled(), "Add to cart button is not clickable"
    
    # Дополнительная проверка: можно проверить, что текст не пустой
    assert button_text.strip() != "", "Button text is empty"


def test_alternative_check_for_button(browser):
    """Альтернативный тест для проверки кнопки (для демонстрации)"""
    browser.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    
    # Используем XPath для поиска кнопки
    add_button = browser.find_elements_by_xpath(
        "//form[@id='add_to_basket_form']//button[contains(@class, 'btn-add-to-basket')]"
    )
    
    # Проверяем, что найдена ровно одна кнопка
    assert len(add_button) == 1, f"Expected 1 button, found {len(add_button)}"
    assert add_button[0].is_displayed(), "Button is not displayed"