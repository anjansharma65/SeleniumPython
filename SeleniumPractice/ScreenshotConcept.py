from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
options = webdriver.ChromeOptions()
# options.headless = True
options.add_argument("--headless=new")
options.add_argument('--incognito')
driver= webdriver.Chrome(options=options)
driver.implicitly_wait(10)
driver.get("https://www.amazon.in/")
time.sleep(5)
# driver.get_screenshot_as_file('Amazon1.png')
S = lambda X:driver.execute_script("return document.body.parentNode.scroll" + X)
driver.set_window_size(S('Width'), S('Height'))
driver.find_element(By.TAG_NAME, "body").screenshot('amazon_full_1.png')
print(driver.title)