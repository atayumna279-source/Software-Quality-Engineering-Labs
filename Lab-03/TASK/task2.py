from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Open the checkbox practice page
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    # Locate the first checkbox
    checkbox = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "(//input[@type='checkbox'])[1]")
        )
    )

    # Check the initial state
    initial_state = checkbox.is_selected()
    print("Initial checkbox state:", initial_state)

    # Click the checkbox
    checkbox.click()
    first_state = checkbox.is_selected()
    print("After first click:", first_state)

    # Verify the state changed
    assert first_state != initial_state

    # Click the checkbox again
    checkbox.click()
    second_state = checkbox.is_selected()
    print("After second click:", second_state)

    # Verify the original state is restored
    assert second_state == initial_state

    print("Exercise 4 completed successfully.")
    driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-03\OUTPUT\output2.png")

finally:
    driver.quit()
