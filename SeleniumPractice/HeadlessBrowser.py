from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
options = webdriver.ChromeOptions()
# options.headless = True
options.add_argument("--headless=new")
options.add_argument('--incognito')
driver= webdriver.Chrome(options=options)
driver.implicitly_wait(10)
driver.get("https://www.amazon.in/")
time.sleep(5)
print(driver.title)
