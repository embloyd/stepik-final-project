import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        '--language',
        action='store',
        default='en',
        help='Выберите язык интерфейса: en, ru, fr, es и т.д.'
    )


@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("--language")
    prefs = {"intl.accept_languages": language}
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", prefs)
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()