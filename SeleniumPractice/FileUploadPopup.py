from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demo.automationtesting.in/FileUpload.html")
time.sleep(5)
driver.find_element(By.ID,"input-4").send_keys("/Users/anjan/Documents/IMG_5458.HEIC") #type='file' should be there of this. otherwise it won't work.
time.sleep(3)
driver.find_element(By.XPATH,"//button[@title='Upload selected files']").click()
time.sleep(3)
