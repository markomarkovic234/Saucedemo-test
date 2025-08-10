import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from time import sleep

# ---------- Helper functions ----------
def open_site(url):
    options = Options()
    # options.add_argument("--headless")  # Uncomment if you don't want browser window
    driver = webdriver.Chrome(service=Service(), options=options)
    driver.maximize_window()
    driver.get(url)
    return driver

def close_browser(driver):
    driver.quit()

# ---------- Load data from CSV ----------
def load_users():
    df = pd.read_csv("users.csv")
    return [(row['username'], row['password']) for _, row in df.iterrows()]

# ---------- Single test looping through all users ----------
def test_login_saucedemo():
    users = load_users()
    for username, password in users:
        driver = open_site("https://www.saucedemo.com/")
        try:
            driver.find_element(By.ID, "user-name").send_keys(username)
            driver.find_element(By.ID, "password").send_keys(password)
            driver.find_element(By.ID, "login-button").click()
            sleep(1)

            assert driver.find_element(By.CLASS_NAME, "inventory_list"), \
                f"Login failed for {username}"
        finally:
            close_browser(driver)
