from selenium import webdriver
import time

driver = webdriver.Chrome()

# Open a website
driver.get("https://www.python.org")
time.sleep(2)

title_before_refresh = driver.title

# Refresh the website
driver.refresh()
time.sleep(2)

title_after_refresh = driver.title

# Print both titles
print("Title Before Refresh:", title_before_refresh)
print("Title After Refresh:", title_after_refresh)

# Compare the titles
if title_before_refresh == title_after_refresh:
    print("Result: The title remained the same.")
else:
    print("Result: The title changed.")

# driver.quit()
