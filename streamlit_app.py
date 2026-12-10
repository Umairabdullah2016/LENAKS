import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

st.title("Fast Streamlit + Headless Chrome")

if st.button("Test Headless Chromium"):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://example.com")
    st.success(f"Page Title: {driver.title}")
    driver.quit()
