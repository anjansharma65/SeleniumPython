import pytest
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as ec
import time

def test_google(driver):
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://google.com")
    assert driver.title == "Google"
    driver.quit()

@pytest.mark.smoke
@pytest.mark.skip
def test_youtube():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.youtube.com/")
    assert driver.title == "Youtube"
    driver.quit()

def test_facebook():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.facebook.com/")
    assert driver.title == "Facebook – log in or sign up"
    driver.quit()

def test_amazon():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.amazon.in/")
    assert driver.title == "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in"
    driver.quit()