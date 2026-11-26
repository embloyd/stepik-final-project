import time
from selenium.webdriver.common.by import By


def test_should_see_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    # Пауза для визуальной проверки языка (пункт 2 критериев)
    time.sleep(30)
    button = browser.find_element(By.CSS_SELECTOR, "button.btn-add-to-basket")
    assert button, "Кнопка добавления в корзину не найдена"
