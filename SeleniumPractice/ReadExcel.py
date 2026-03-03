import xlrd
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as ec
import time
driver= webdriver.Chrome()
driver.get("https://app.hubspot.com/login")
username = driver.find_element(By.ID,"username")
password = driver.find_element(By.ID,"password")
workbook = xlrd.open_workbook("DataFile.xlsx")
sheet = workbook.sheet_by_name("Sheet1")
rows = sheet.nrows
cols = sheet.ncols
print(rows)
print(cols)
for i in range(1,rows):
    username_value = sheet.cell_value(i,0)
    password_value = sheet.cell_value(i,1)
    print(username +" "+ password)
    username.send_keys(username_value)
    password.send_keys(password_value)

