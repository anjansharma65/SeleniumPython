from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
driver= webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://demoqa.com/frames")
time.sleep(5)
driver.switch_to.frame("frame1")
heading = driver.find_element(By.ID,"sampleHeading")
print(heading.text)
driver.switch_to.default_content()