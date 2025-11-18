from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

action = ActionChains(driver)

try:
    elem = driver.find_element(By.TAG_NAME, "h1")

    action.move_to_element(elem).click().perform()
    print("Move & click: done")

    action.double_click(elem).perform()
    print("Double click: done")

    action.context_click(elem).perform()
    print("Context click: done")

except Exception as e:
    print(f"Element actions error: {e}")

try:
    source = driver.find_element(By.ID, "source")
    target = driver.find_element(By.ID, "target")
    action.drag_and_drop(source, target).perform()
    print("Drag & drop: done")
except Exception as e:
    print(f"Drag & drop error: {e}")

driver.quit()
