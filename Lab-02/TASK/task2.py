from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_forms.asp")

# By ID
username1 = driver.find_element(By.ID, "fname")
print("Username field found using ID")

# By Name
username2 = driver.find_element(By.NAME, "fname")
print("Username field found using Name")

# By CSS Selector
username3 = driver.find_element(By.CSS_SELECTOR, "#fname")
print("Username field found using CSS Selector")

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-02\OUTPUT\output2.png")
driver.quit()
