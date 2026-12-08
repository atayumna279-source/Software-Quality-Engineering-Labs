from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/alerts")

# Enter Name
name = "Yumna Atta"

# Click Prompt Button
driver.find_element(By.ID, "promtButton").click()

# Switch to Alert
alert = driver.switch_to.alert

# Print Prompt Message
print("Prompt Message:", alert.text)

# Enter Name and Accept
alert.send_keys(name)
alert.accept()

time.sleep(2)

# Get Result
result = driver.find_element(By.ID, "promptResult").text

print("Result:", result)

# Verify Name
if name in result:
    print("Verification Successful")
else:
    print("Verification Failed")

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-04\OUTPUT\output3.png")
driver.quit()
