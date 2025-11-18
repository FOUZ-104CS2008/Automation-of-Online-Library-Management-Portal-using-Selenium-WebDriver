from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

# Launch Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("http://127.0.0.1:5000")

time.sleep(2)

# 🟩 Step 1: Issue Book Automatically
driver.find_element(By.XPATH, "//button[contains(text(),'Issue Book')]").click()
time.sleep(1)
driver.find_element(By.NAME, "usn").send_keys("1MS23CS001")
driver.find_element(By.NAME, "title").send_keys("Python Basics")
driver.find_element(By.XPATH, "//input[@value='Issue Book']").click()

print("✅ Book issued successfully.")
time.sleep(2)

# 🔁 Go back to home page before next step
driver.get("http://127.0.0.1:5000")
time.sleep(2)

# 🟨 Step 2: Return Book (manual date input)
driver.find_element(By.XPATH, "//button[contains(text(),'Return Book')]").click()
time.sleep(1)
driver.find_element(By.NAME, "usn").send_keys("1MS23CS001")
driver.find_element(By.NAME, "title").send_keys("Python Basics")

print("\n🟡 Please manually type the RETURN DATE in the browser, then press Submit on the page.")
input("👉 Press ENTER here *after* you submit the form in browser... ")

print("✅ Return submitted successfully.")

driver.quit()

# 🧾 Step 3: Verify Excel update
df = pd.read_excel("books.xlsx")
print("\n📘 Excel file updated:\n")
print(df)
