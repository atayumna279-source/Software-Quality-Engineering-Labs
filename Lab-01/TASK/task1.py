
from selenium import webdriver
import time

driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)

# Open Wikipedia
driver.get("https://www.wikipedia.org")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

# Open Python website
driver.get("https://www.python.org")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)

# Browser navigation
driver.back()
time.sleep(1)
driver.back()

print("After Back Twice:", driver.title)

driver.forward()
print("After Forward Once:", driver.title)

driver.quit()
