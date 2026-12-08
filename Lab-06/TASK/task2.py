from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")
    driver.maximize_window()

    time.sleep(3)

    # Locate Google's top navigation header
    header = driver.find_element(By.CSS_SELECTOR, "header")

    # Capture only the header
    screenshot_path = (
        Path(__file__).resolve().parent.parent
        / "SCREENSHOTS"
        / "header_screenshot.png"
    )
    header.screenshot(str(screenshot_path))

    print("Header screenshot saved successfully")

finally:
    driver.quit()
