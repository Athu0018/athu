from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
# Store first window handle
w1 = driver.current_window_handle

driver.get("https://the-internet.herokuapp.com/iframe")
time.sleep(3)

# Open new tab
driver.execute_script("window.open('https://google.com', '_blank');")
time.sleep(3)

# List all open windows
windows = driver.window_handles

# Switch to second window (Google)
driver.switch_to.window(windows[1])
time.sleep(3)

# Switch back to first window (iframe page)
driver.switch_to.window(w1)
time.sleep(3)

# Window operations
driver.maximize_window()
time.sleep(3)

# Cookies
cookies = driver.get_cookies()
print(cookies)
time.sleep(3)

driver.add_cookie({'name': 'key', 'value': 'value'})
time.sleep(3)

driver.delete_cookie('key')
time.sleep(3)

driver.delete_all_cookies()

# Alert handling
driver.execute_script("alert('Test alert');")
alert = driver.switch_to.alert
print(alert.text)
time.sleep(3)

alert.accept()

# Frame handling
frame_element = driver.find_element(By.ID, "mce_0_ifr")
driver.switch_to.frame(frame_element)
time.sleep(3)


# Inside iframe
text_box = driver.find_element(By.ID, "tinymce")
text_box.clear()
time.sleep(8)

text_box.send_keys("Hello inside iframe!")
time.sleep(9)


driver.switch_to.default_content()

time.sleep(5)
driver.quit()
