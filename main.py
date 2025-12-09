import os
import time
import schedule
import pandas as pd
from files.change import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def send_whatsapp_message(phone_number, message):
    """
    Initializes selenium and sends a whatsapp message using a direct URL.
    Includes error handling for invalid phone numbers.
    """
    try:
        chrome_options = Options()
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920x1080")
        
        session_path = os.path.abspath("whatsapp_session")
        chrome_options.add_argument(f"user-data-dir={session_path}")
        
        driver = webdriver.Chrome(options=chrome_options)
        
        url = f"https://web.whatsapp.com/send?phone={phone_number}&text={message}"
        driver.get(url)
        
        print(f"Opening chat with {phone_number}...")
        
        wait = WebDriverWait(driver, 60)
        
        try:
            send_button = wait.until(EC.element_to_be_clickable((By.XPATH, SEND_BUTTON_XPATH)))
            send_button.click()
            print(f"Successfully sent message to {phone_number}: {message}")
            time.sleep(5)

        except TimeoutException:
            # If the send button isn't found, check for the "OK" button on the invalid number pop-up
            print("Send button not found. Checking for invalid number pop-up...")
            ok_button_xpath = '//div[@data-testid="popup-controls-ok"]'
            try:
                wait.until(EC.presence_of_element_located((By.XPATH, ok_button_xpath)))
                print(f"Error: The phone number {phone_number} is invalid or not on WhatsApp.")
            except TimeoutException:
                print("Unknown error: Neither the send button nor the invalid number pop-up was found.")

    except Exception as e:
        print(f"An unexpected error occurred while processing {phone_number}: {e}")
        
    finally:
        if driver:
            driver.quit()
def schedule_tasks():
    """Reads the CSV and schedules the WhatsApp reminder jobs."""
    try:
        df = pd.read_csv("schedule.csv")
        schedule.clear()
        for index, row in df.iterrows():
            schedule.every().day.at(f"{row['Hour']:02d}:{row['Min']:02d}").do(send_whatsapp_message, phone_number=row['PhoneNumber'], message=row['WhatToDo'])
        print("Schedule updated successfully from CSV.")
    except Exception as e:
        print(f"Could not schedule tasks. Error: {e}")


schedule_tasks()
while True:
    schedule.run_pending()
    time.sleep(1)