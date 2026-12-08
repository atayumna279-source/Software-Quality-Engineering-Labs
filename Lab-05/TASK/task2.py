from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # Implicit Wait
    driver.implicitly_wait(10)

    start = time.time()

    button1 = driver.find_element(By.ID, "enableAfter")

    end = time.time()

    implicit_time = end - start

    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

    # Explicit Wait
    start = time.time()

    button2 = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )

    end = time.time()

    explicit_time = end - start

    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

    driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-05\OUTPUT\output2.png")

finally:
    driver.quit()
