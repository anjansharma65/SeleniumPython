from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as ec
import time


driver= webdriver.Chrome()
driver.get("https://app.hubspot.com/login")
wait = WebDriverWait(driver, 10)
wait.until(ec.title_contains("HubSpot"))
print(driver.title)
emailid = wait.until(ec.presence_of_element_located((By.ID,"username")))
emailid.send_keys("test@gmail.com")
signupLink = wait.until(ec.element_to_be_clickable((By.LINK_TEXT,"create an account")))
print(signupLink.text)
signupLink.click()
# driver.find_element(By.XPATH,"//*[text()='Continue']").click()
time.sleep(5)