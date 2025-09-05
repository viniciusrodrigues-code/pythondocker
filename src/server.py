from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def open_google():
    options = Options()
    options.binary_location = "/usr/bin/chromium"  # aponta para o Chromium do apt
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.google.com")
    print("Opened Google homepage")
    driver.quit()

if __name__ == "__main__":
    open_google()
