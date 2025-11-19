from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")
time.sleep(3)

try:
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "elementId"))
    )
    element.click()
except NoSuchElementException:
    print("Element not found")
except TimeoutException:
    print("Timeout waiting for element")

driver.quit()
