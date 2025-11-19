from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")
time.sleep(3)

select_element = driver.find_element(By.ID, "dropdownId")
select = Select(select_element)

select.select_by_index(1)
select.select_by_value("optionValue")
select.select_by_visible_text("Option Text")

select.deselect_all()

options = select.options
selected_options = select.all_selected_options


multi_select_element = driver.find_element(By.ID,"cars")
multi_select = Select(multi_select_element)

multi_select.select_by_visible_text("Volvo")
multi_select.deselect_by_visible_text("Volvo")

multi_select.select_by_index(1)
multi_select.select_by_value("audi")

all_selected_opt_list = multi_select.all_selected_options
for option in all_selected_opt_list:
    print(option.text)

multi_select.deselect_by_index(0)
multi_select.select_by_value("audi")
multi_select.deselect_all()

driver.quit()
