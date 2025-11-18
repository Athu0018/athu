from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

interactions = [
    ("click", By.ID, "buttonId", lambda e: e.click()),
    ("input", By.NAME, "inputName", lambda e: (e.send_keys("test"), e.clear())),
    ("submit", By.TAG_NAME, "form", lambda e: e.submit()),
]

for name, by, value, action in interactions:
    try:
        element = driver.find_element(by, value)
        action(element)
        print(f"{name}: done")
    except:
        print(f"{name}: failed")

driver.quit()
