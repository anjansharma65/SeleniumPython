from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demoqa.com/alerts")
time.sleep(5)
driver.find_element(By.ID,"alertButton").click()
time.sleep(3)
alert = driver.switch_to.alert
print(alert.text)
alert.accept()
time.sleep(3)
driver.switch_to.default_content()