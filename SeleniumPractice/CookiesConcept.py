from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.amazon.in/")
time.sleep(5)
print(driver.get_cookies())
driver.add_cookie({"name": "python", "value": "automation"})
print(driver.get_cookies())
# cookies = driver.get_cookies()
# time.sleep(3)
# for cook in cookies:
#     print(cook)