from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

cell = driver.find_element(
    By.XPATH, "//table//tr[3]/td[2]"
)

print("Cell text:", cell.text)

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-02\OUTPUT\output4.png")
driver.quit()
