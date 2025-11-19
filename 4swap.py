from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")
time.sleep(3)

action = ActionChains(driver)

element1 = driver.find_element(By.ID, "column-a")
element2 = driver.find_element(By.ID, "column-b")

swapped = action.drag_and_drop(element1, element2).perform()

time.sleep(5)

wait = WebDriverWait(driver,15)
actions = ActionChains(driver)

logos=driver.find_elements(By.XPATH,"//h2[contains(normalize-space(.),'Prominent Recruiters')]/following::img")

if len(logos)>=3:
    third_logo=wait.until(EC.visibility_of(logos[2]))
    time.sleep(2)
    actions.click_and_hold(third_logo).move_by_offset(-100, 0).release().perform()

    print("Dragged 3rd logo 100px to the left.")
    time.sleep(2)
else:
    print("Less than 3 logos found")
driver.quit()
driver.quit()
