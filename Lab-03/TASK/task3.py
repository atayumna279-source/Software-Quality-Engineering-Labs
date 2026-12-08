from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Open the practice registration form
    driver.get("https://demoqa.com/automation-practice-form")

    # Locate the radio buttons
    male = wait.until(
        EC.presence_of_element_located((By.ID, "gender-radio-1"))
    )
    female = driver.find_element(By.ID, "gender-radio-2")
    other = driver.find_element(By.ID, "gender-radio-3")

    # Select Male using its label
    driver.find_element(
        By.XPATH, "//label[@for='gender-radio-1']"
    ).click()

    print("Male selected:", male.is_selected())

    # Select Female using its label
    driver.find_element(
        By.XPATH, "//label[@for='gender-radio-2']"
    ).click()

    print("Male selected after second click:", male.is_selected())
    print("Female selected:", female.is_selected())
    print("Other selected:", other.is_selected())

    # Verify that only Female is selected
    assert female.is_selected()
    assert not male.is_selected()
    assert not other.is_selected()

    print("Exercise 5 completed successfully.")
    driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-03\OUTPUT\output3.png")

finally:
    driver.quit()
