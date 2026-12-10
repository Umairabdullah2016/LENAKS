import shutil
import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

st.title("Fast Streamlit + Headless Chrome")

def get_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    for bin_path in ("/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"):
        if shutil.which(bin_path):
            options.binary_location = bin_path
            break

    driver_path = shutil.which("chromedriver") or "/usr/bin/chromedriver"
    service = Service(executable_path=driver_path)
    return webdriver.Chrome(service=service, options=options)

if st.button("Test Headless Chromium"):
    driver = None
    try:
        driver = get_driver()
        driver.get("https://example.com")
        st.success(f"Page Title: {driver.title}")
    except Exception as e:
        st.error(f"Error: {e}")
    finally:
        if driver:
            driver.quit()
