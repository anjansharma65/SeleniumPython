from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as ec
import time


driver= webdriver.Chrome()
driver.get("https://www.amazon.in/")
wait = WebDriverWait(driver,10)
wait.until(ec.element_to_be_clickable((By.LINK_TEXT,"Bestsellers")))
best_seller = driver.find_element(By.LINK_TEXT,'Bestsellers')
driver.execute_script("arguments[0].click();",best_seller)
title = driver.execute_script("return document.title;")
print(title)
#refresh
driver.execute_script("history.go(0);")
# driver.execute_script("alert('Hello World');")
print(driver.execute_script("return document.documentElement.innerText;"))
#scroll to last
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#scroll to specific element
time.sleep(5)
heading_text = driver.find_element(By.XPATH,"//*[text()='See personalized recommendations']")
driver.execute_script("arguments[0].scrollIntoView(true);",heading_text)
time.sleep(5)
#print user agent details
print(driver.execute_script("return navigator.userAgent;"))
# by java script we can pass the input by using sendkeys
time.sleep(5)