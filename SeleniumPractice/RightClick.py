from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demoqa.com/buttons")
time.sleep(5)
source = driver.find_element(By.ID, "rightClickBtn")
act = ActionChains(driver)
act.context_click(source).perform()
output = driver.find_element(By.ID, "rightClickMessage")
if(output.is_displayed()):
    print(output.text)
time.sleep(5)
