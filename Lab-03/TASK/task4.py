from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Open the practice dropdown page
    driver.get("https://the-internet.herokuapp.com/dropdown")

    # Locate the dropdown
    dropdown_element = wait.until(
        EC.presence_of_element_located((By.ID, "dropdown"))
    )

    dropdown = Select(dropdown_element)

    # 1. Select by visible text
    dropdown.select_by_visible_text("Option 1")
    print("Selected by visible text:",
          dropdown.first_selected_option.text)

    # 2. Select by index
    dropdown.select_by_index(2)
    print("Selected by index:",
          dropdown.first_selected_option.text)

    # 3. Select by value
    dropdown.select_by_value("1")
    print("Selected by value:",
          dropdown.first_selected_option.text)

    print("Exercise 6 completed successfully.")
    driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-03\OUTPUT\output4.png")

finally:
    driver.quit()
