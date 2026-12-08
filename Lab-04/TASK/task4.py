from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/alerts")

# First Run - Accept
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert

print("First Alert:", alert.text)

alert.accept()

time.sleep(2)

result1 = driver.find_element(By.ID, "confirmResult").text

print("After Accept:", result1)

# Second Run - Dismiss
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert

print("Second Alert:", alert.text)

alert.dismiss()

time.sleep(2)

result2 = driver.find_element(By.ID, "confirmResult").text

print("After Dismiss:", result2)

# Compare Results
print("\nComparison:")
print("Accept Result:", result1)
print("Dismiss Result:", result2)

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-04\OUTPUT\output4.png")
driver.quit()
