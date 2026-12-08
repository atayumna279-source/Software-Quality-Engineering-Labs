from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Button 1: Wait until enabled and clickable
    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button1.click()
    print("Button 1 clicked successfully")

    # Button 2: Wait until clickable
    button2 = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    button2.click()
    print("Button 2 clicked successfully")

    # Button 3: Wait until visible and clickable
    button3 = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    button3.click()
    print("Button 3 clicked successfully")

    driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-05\OUTPUT\output1.png")

finally:
    driver.quit()
