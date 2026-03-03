from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.amazon.in/")
time.sleep(5)
driver.find_element(By.XPATH,"//a[text()='Bestsellers']").click()
time.sleep(3)
driver.back()
driver.forward()
driver.back()
driver.refresh()