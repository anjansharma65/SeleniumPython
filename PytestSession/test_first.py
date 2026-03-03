import pytest

@pytest.mark.usefixtures("driver")
class TestCase:
    def test_google(self):
        self.driver.implicitly_wait(10)
        self.driver.get("https://google.com")
        assert self.driver.title == "Google"

    def test_youtube(self):
        self.driver.implicitly_wait(10)
        self.driver.get("https://www.youtube.com/")
        assert self.driver.title == "YouTube"
