from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")
time.sleep(3)

element = driver.find_element(By.ID, "column-a")
text = element.text
attribute_value = element.get_attribute("href")
dom_attribute = element.get_dom_attribute("data-id")
tag_name = element.tag_name
size = element.size
location = element.location
rect = element.rect

# element.screenshot()

is_visible = element.is_displayed()
is_enabled = element.is_enabled()
is_selected = element.is_selected()

time.sleep(50)
driver.quit()
