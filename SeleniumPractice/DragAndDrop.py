from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demo.automationtesting.in/Static.html")
time.sleep(5)
source = driver.find_element(By.ID,"node")
target = driver.find_element(By.ID,"droparea")
act = ActionChains(driver)
# act.drag_and_drop(source,target).perform()
act.click_and_hold(source).move_to_element(target).release().perform()
time.sleep(5)