from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

print(driver.current_url)
print(driver.title)
print(driver.page_source)

driver.refresh()
driver.back()
driver.forward()

driver.close()
driver.quit()
