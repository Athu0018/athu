from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

locators = [
    (By.ID, "elementId", "ID"),
    (By.NAME, "elementName", "NAME"),
    (By.CLASS_NAME, "className", "CLASS_NAME"),
    (By.TAG_NAME, "h1", "TAG_NAME"),
    (By.LINK_TEXT, "Exact Link Text", "LINK_TEXT"),
    (By.PARTIAL_LINK_TEXT, "Learn more", "PARTIAL_LINK_TEXT"),
    (By.XPATH, "//div[@id='example']", "XPATH"),
    (By.CSS_SELECTOR, ".exampleClass", "CSS_SELECTOR"),
]

for by, value, name in locators:
    try:
        element = driver.find_element(by, value)
        print(f"{name}: found" + (f" - {element.text}" if name in ["TAG_NAME", "PARTIAL_LINK_TEXT"] else ""))
    except:
        print(f"{name}: not found")

try:
    elements = driver.find_elements(By.CLASS_NAME, "commonClass")
    print(f"Multiple CLASS_NAME: {len(elements)} found")
except:
    print("Multiple CLASS_NAME: not found")

driver.quit()
