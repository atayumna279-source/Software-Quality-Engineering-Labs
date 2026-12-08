from selenium import webdriver
import time
from pathlib import Path

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)

try:
    websites = {
        "google": "https://www.google.com",
        "wikipedia": "https://www.wikipedia.org",
        "youtube": "https://www.youtube.com"
    }
    output_dir = Path(__file__).resolve().parent.parent / "SCREENSHOTS"
    output_dir.mkdir(parents=True, exist_ok=True)

    for name, url in websites.items():
        driver.get(url)
        time.sleep(3)

        screenshot_path = output_dir / f"{name}_screenshot.png"
        driver.save_screenshot(str(screenshot_path))

        print(screenshot_path.name, "saved successfully")

finally:
    driver.quit()
