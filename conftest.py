import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    """Добавляем возможность передавать язык через командную строку"""
    parser.addoption(
        '--language',
        action='store',
        default='en',
        help='Choose language: en, es, fr, ru, etc.'
    )


@pytest.fixture(scope='function')
def browser(request):
    """Фикстура для запуска браузера с указанным языком"""

    # Получаем язык из командной строки
    user_language = request.config.getoption('language')

    # Настраиваем опции Chrome для установки языка
    options = Options()
    options.add_experimental_option(
        'prefs',
        {'intl.accept_languages': user_language}
    )

    # Запускаем браузер
    browser = webdriver.Chrome(options=options)

    # Передаём браузер в тест
    yield browser

    # Закрываем браузер после теста
    browser.quit()