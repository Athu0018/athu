from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

driver.implicitly_wait(10)

element_by_id = driver.find_element(By.ID, "column-a")
print(element_by_id.text)
# element_by_name = driver.find_element(By.NAME, "elementName")
# element_by_class = driver.find_element(By.CLASS_NAME, "className")
# element_by_tag = driver.find_element(By.TAG_NAME, "tagName")
# element_by_link_text = driver.find_element(By.LINK_TEXT, "Exact Link Text")
# element_by_partial_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Partial Link")
# element_by_xpath = driver.find_element(By.XPATH, "//div[@id='example']")
# element_by_css = driver.find_element(By.CSS_SELECTOR, ".exampleClass")

form = driver.find_element(By.TAG_NAME, "form")
form.submit()

elements = driver.find_elements(By.CLASS_NAME, "commonClass")

checkbox1 = driver.find_element(By.XPATH, "//form[@id='checkboxes']/input[1]")
checkbox2 = driver.find_element(By.XPATH, "//form[@id='checkboxes']/input[2]")

checkbox1.click()
time.sleep(5)
checkbox1.click()
time.sleep(5)
checkbox2.click()
time.sleep(5)
checkbox2.click()
time.sleep(5)
if not checkbox1.is_selected():
    checkbox1.click()

    time.sleep(5)
if not checkbox2.is_selected():
    checkbox2.click()
    time.sleep(5)

driver.quit()
