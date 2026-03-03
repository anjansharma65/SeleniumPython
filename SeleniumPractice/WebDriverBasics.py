import time
from os import wait
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get('https://www.google.com')
print(driver.title)
driver.find_element(By.NAME, "q").send_keys("ufc fights")
time.sleep(5)
optionList = driver.find_elements(By.CSS_SELECTOR,'ul.G43f7e li div.wM6W7d span')
print(len(optionList))
for option in optionList:
    print(option.text)
    if option.text == "ufc fights coming up":
        option.click()
        break
time.sleep(5)
driver.quit()