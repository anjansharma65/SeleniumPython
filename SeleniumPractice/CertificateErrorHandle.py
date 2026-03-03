import time

from selenium import webdriver
from selenium.webdriver import DesiredCapabilities
from selenium.webdriver.chrome.options import Options

# options = Options()
# options.add_argument('--allow-running-insecure-content')
# options.add_argument('--ignore-certificate-errors')
# driver = webdriver.Chrome(options=options)
options=Options()
options.accept_insecure_certs = True
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)
driver.get("https://expired.badssl.com/")
time.sleep(5)