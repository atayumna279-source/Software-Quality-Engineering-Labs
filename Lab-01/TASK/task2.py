from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

driver.back()
time.sleep(1)

driver.back()
time.sleep(1)

print("Title after Back Twice:", driver.title)
print("URL after Back Twice:", driver.current_url)

driver.forward()
time.sleep(1)

print("Title after Forward Once:", driver.title)
print("URL after Forward Once:", driver.current_url)

driver.quit()
