from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/alerts")

# Click Confirmation Button
driver.find_element(By.ID, "confirmButton").click()

# Switch to Alert
alert = driver.switch_to.alert

# Print Alert Message
print("Alert Message:", alert.text)

# Click Cancel
alert.dismiss()

time.sleep(2)

# Verify Result
result = driver.find_element(By.ID, "confirmResult").text

print("Result:", result)

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-04\OUTPUT\output2.png")
driver.quit()
