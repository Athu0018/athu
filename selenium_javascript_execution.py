from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

title = driver.execute_script("return document.title;")
print(f"Sync JS: {title}")

result = driver.execute_async_script("""
var callback = arguments[arguments.length - 1];
window.setTimeout(function() {
    callback('Async script result');
}, 1000);
""")
print(f"Async JS: {result}")

driver.quit()
