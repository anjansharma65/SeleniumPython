import time
from os import wait
from sys import executable, exception
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.common.by import By
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

browserName = "opera"
if browserName == "chrome":
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
elif browserName == "firefox":
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
elif browserName == "safari":
    driver = webdriver.Safari()
else:
    print("Please enter the correct browser: "+browserName)
    raise Exception("Please enter the correct browser: "+browserName)

driver.implicitly_wait(5)
driver.get("https://app.hubspot.com/login")
driver.find_element(By.ID, "username").send_keys("anjan@gmail.com")
driver.find_element(By.XPATH, "//*[text()='Continue']").click()
print(driver.title)
time.sleep(5)
driver.quit()