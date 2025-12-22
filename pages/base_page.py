import allure
from playwright.sync_api import Page, Error

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @allure.step("Открыть страницу '{url}'")
    def open(self, url: str):
        try:
            self.page.goto(url, wait_until="domcontentloaded", timeout=60000)
        except Error as e:
            raise AssertionError(f"Не удалось открыть страницу {url} за 60 секунд. Возможны проблемы с сетью.") from e

    def get_title(self) -> str:
        return self.page.title()

    def get_url(self) -> str:
        return self.page.url
