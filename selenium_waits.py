from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

driver.implicitly_wait(10)
print("Implicit wait: 10s")

try:
    element = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "clickableElement"))
    )
    print("Explicit wait: element clickable")
except Exception as e:
    print(f"Explicit wait: failed - {e}")

driver.quit()
