from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
import time
from selenium.webdriver.support.ui import Select

def select_Values(optionsList,values_list):
    if not values_list[0] =='all':
        for i in optionsList:
            print(i.text)
            for j in range(len(values_list)):
                if i.text == values_list[j]:
                    i.click()
                    break
    else:
        try:
            for i in optionsList:
                i.click()
        except Exception as e:
            print(e)


service = ChromeService(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.implicitly_wait(5)
driver.get("https://www.jqueryscript.net/demo/Drop-Down-Combo-Tree/")
print(driver.title)
time.sleep(2)
driver.find_element(By.ID,"justAnInputBox").click()
time.sleep(2)
dropdwon_list = driver.find_elements(By.CSS_SELECTOR,"span.comboTreeItemTitle")
# values_list = ['choice 2' , 'choice 3' , 'choice 6 2 1']
values_list = ['all']
select_Values(dropdwon_list,values_list)
# select_Values(dropdwon_list,'choice 3')
# select_Values(dropdwon_list,'choice 6 2 1')
# for i in dropdwon_list:
#     print(i.text)
#     if i.text == 'choice 6 2 3':
#         i.click()
#         break
time.sleep(5)