from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://example.com")

driver.execute_script("window.open('https://google.com', '_blank');")
print("New tab: opened")

driver.maximize_window()
print("Window: maximized")

driver.minimize_window()
print("Window: minimized")

try:
    driver.fullscreen_window()
    print("Window: fullscreen")
except Exception as e:
    print(f"Fullscreen: failed - {e}")

driver.set_window_size(1024, 768)
print("Size: set to 1024x768")

print(f"Cookies: {len(driver.get_cookies())}")
driver.add_cookie({'name': 'key', 'value': 'value'})
print("Cookie: added")
driver.delete_cookie('key')
print("Cookie: deleted")
driver.delete_all_cookies()
print("Cookies: all deleted")

for action in ["accept", "dismiss", "send_keys", "text"]:
    try:
        alert = driver.switch_to.alert
        if action == "accept":
            alert.accept()
            print("Alert: accepted")
        elif action == "dismiss":
            alert.dismiss()
            print("Alert: dismissed")
        elif action == "send_keys":
            alert.send_keys("text")
            print("Alert: keys sent")
        elif action == "text":
            print(f"Alert text: {alert.text}")
    except Exception as e:
        print(f"Alert {action}: no alert - {e}")

for frame in ["frameName", 0, "iframe"]:
    try:
        if frame == "frameName":
            driver.switch_to.frame(frame)
            print("Frame: by name")
        elif frame == 0:
            driver.switch_to.frame(frame)
            print("Frame: by index")
        elif frame == "iframe":
            frame_element = driver.find_element(By.TAG_NAME, "iframe")
            driver.switch_to.frame(frame_element)
            print("Frame: by element")
    except Exception as e:
        print(f"Frame {frame}: not found - {e}")

driver.switch_to.parent_frame()
print("Frame: parent")
driver.switch_to.default_content()
print("Frame: default")

driver.quit()
