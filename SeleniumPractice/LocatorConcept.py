from os import wait

from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
import time

service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.implicitly_wait(5)
driver.get("https://www.orangehrm.com/en/30-day-free-trial")
print(driver.title)
driver.find_element(By.XPATH, "//button[text()='Allow all']").click()
username = driver.find_element(By.XPATH, "//input[@name='subdomain']")
name = driver.find_element(By.XPATH, "//input[@name='Name']")
email = driver.find_element(By.ID, "Form_getForm_Email")
phoneNo = driver.find_element(By.ID, "Form_getForm_Contact")
#policyLink = driver.find_element(By.LINK_TEXT, " Privacy Policy. ")
username.send_keys("anjan65")
name.send_keys("Anjan Sharma")
email.send_keys("sample@gmail.com")
phoneNo.send_keys("123456")
time.sleep(5)
#policyLink.click()