from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/alerts")

# 1. Simple Alert
driver.find_element(By.ID, "alertButton").click()

alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

time.sleep(2)

# 2. Confirmation Alert
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()

time.sleep(2)

# 3. Prompt Alert
driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Prompt Alert:", alert.text)
alert.send_keys("Yumna")
alert.accept()

time.sleep(2)

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-04\OUTPUT\output1.png")
driver.quit()
