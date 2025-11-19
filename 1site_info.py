from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")
time.sleep(3)

print(driver.current_url)
print(driver.title)
print(driver.page_source)

driver.set_page_load_timeout(20)

original_window = driver.current_window_handle
print(original_window, type(original_window))

# get all window handles
all_windows = driver.window_handles
print(all_windows, type(all_windows))  # prints list of window handles

# switch to any window that is not the original one
for window in all_windows:
    if window != original_window:
        driver.switch_to.window(window)
        break

driver.refresh()
driver.close()
driver.quit()