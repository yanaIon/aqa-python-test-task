import pytest
from playwright.sync_api import Page

@pytest.fixture(scope="function")
def context_creation_args(browser_type_launch_args):
    return {
        "viewport": {"width": 1920, "height": 1080},
    }
