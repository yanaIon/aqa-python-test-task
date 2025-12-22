import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("Login")
class TestLogin:

    @allure.story("Successful Login")
    def test_successful_login(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        
        assert "inventory.html" in page.url, "URL did not change to inventory"

    @allure.story("Login with wrong password")
    def test_login_wrong_password(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "wrong_password")
        
        error = login_page.get_error_message()
        assert "Epic sadface: Username and password do not match any user in this service" in error

    @allure.story("Login with locked out user")
    def test_login_locked_out_user(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")
        
        error = login_page.get_error_message()
        assert "Epic sadface: Sorry, this user has been locked out." in error

    @allure.story("Login with empty fields")
    def test_login_empty_fields(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("", "")
        
        error = login_page.get_error_message()
        assert "Epic sadface: Username is required" in error

    @allure.story("Performance glitch user")
    def test_performance_glitch_user(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("performance_glitch_user", "secret_sauce")
        
        assert "inventory.html" in page.url, "URL did not change to inventory for performance glitch user"
