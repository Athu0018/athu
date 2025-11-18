from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

try:
    element = driver.find_element(By.TAG_NAME, "h1")

    print(f"Text: {element.text}")
    print(f"Attr 'href': {element.get_attribute('href')}")
    print(f"DOM Attr 'data-id': {element.get_dom_attribute('data-id')}")
    print(f"Tag: {element.tag_name}")
    print(f"Size: {element.size}")
    print(f"Location: {element.location}")
    print(f"Rect: {element.rect}")

    element.screenshot("element.png")
    print("Screenshot: saved")

    print(f"Displayed: {element.is_displayed()}")
    print(f"Enabled: {element.is_enabled()}")
    print(f"Selected: {element.is_selected()}")

except Exception as e:
    print(f"Error: {e}")

driver.quit()
