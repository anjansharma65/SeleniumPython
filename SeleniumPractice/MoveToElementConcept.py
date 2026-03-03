from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.spicejet.com/")
time.sleep(5)
move_ele = driver.find_element(By.XPATH,"(//div[text()='SpiceClub'])[1]")
action_chains = ActionChains(driver)
action_chains.move_to_element(move_ele).perform()
earnPoints = driver.find_element(By.XPATH,"//div[text()='Earn Points']")
earnPoints.click()
time.sleep(5)
