from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")
print("First Website Title:", driver.title)
print("First Website URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Second Website Title:", driver.title)
print("Second Website URL:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
print("After Back Title:", driver.title)

driver.forward()
time.sleep(2)
print("After Forward Title:", driver.title)

driver.refresh()
time.sleep(2)
print("After Refresh Title:", driver.title)

driver.save_screenshot(r"C:\Users\yumna\Downloads\SQE-LABS-YUMNA\Lab-01\OUTPUT\output4.png")
driver.quit()
