import pytest
from playwright.sync_api import sync_playwright
from utils.config import HEADLESS

#creanco casos basicos = fixtures
@pytest.fixture(scope="session") #al momento de iniciar la sesion
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        yield browser #uso de browser dentro de multiples tests, una vez que se termine la session recien pasamos a lo siguiente, tidi sin necesidad de crear y cerrar el browser en cada test
        browser.close()

#crando pagina dentro del contexto del browser y cerrando el contexto al finalizar el test
@pytest.fixture
def page(browser):
    context = browser.new_context() #recibe browser y crea un nuevo contexto
    page = context.new_page() #nueva pagina
    yield page
    context.close() #cierro la pestaña