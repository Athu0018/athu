from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

try:
    select_element = driver.find_element(By.ID, "dropdownId")
    select = Select(select_element)

    select.select_by_index(1)
    print("Select by index: done")

    select.select_by_value("optionValue")
    print("Select by value: done")

    select.select_by_visible_text("Option Text")
    print("Select by text: done")

    select.deselect_all()
    print("Deselect all: done")

    print(f"Options: {len(select.options)}")
    print(f"Selected: {len(select.all_selected_options)}")

except Exception as e:
    print(f"Error: {e}")

driver.quit()
