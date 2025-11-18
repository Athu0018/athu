from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

try:
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "elementId"))
    )
    element.click()
    print("Element: found & clicked")
except TimeoutException:
    print("Timeout: waiting for element")
except NoSuchElementException:
    print("Element: not found")
except Exception as e:
    print(f"Error: {e}")

driver.quit()
