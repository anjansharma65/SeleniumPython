from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
import time
from selenium.webdriver.support.ui import Select

service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.implicitly_wait(5)
driver.get("https://www.orangehrm.com/en/30-day-free-trial")
print(driver.title)
driver.find_element(By.XPATH, "//button[text()='Allow all']").click()
# def select_values(element,value):
#     select = Select(element)
#     countryoptions = select.options
#     for i in countryoptions:
#         print(i.text)
#         if i.text == "India":
#             i.click()
#             break
    #select.select_by_visible_text(value)


# country_list = driver.find_element(By.ID,"Form_getForm_Country")
# select_values(country_list,"India")
#select = Select(country_list)
#select.select_by_visible_text("India")
#select.select_by_index(4)
country_options = driver.find_elements(By.XPATH, "//select[@id='Form_getForm_Country']/option")
print(len(country_options))
for i in country_options:
    print(i.text)
    if i.text == "India":
        i.click()
        break
time.sleep(5)