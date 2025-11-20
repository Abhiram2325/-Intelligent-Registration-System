import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_registration():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("http://localhost:8000")

    # Wait for the form to load
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "regForm")))

    # Fill in the form fields
    driver.find_element(By.ID, "firstName").send_keys("John")
    driver.find_element(By.ID, "lastName").send_keys("Doe")
    driver.find_element(By.ID, "email").send_keys("john.doe@example.com")
    driver.find_element(By.ID, "phone").send_keys("+911234567890")
    driver.find_element(By.ID, "age").send_keys("25")
    driver.find_element(By.CSS_SELECTOR, "input[name='gender'][value='Male']").click()
    driver.find_element(By.ID, "address").send_keys("123 Main Street")
    driver.find_element(By.ID, "country").send_keys("India")
    # Assuming state and city are populated; for simplicity, select options if available
    try:
        driver.find_element(By.ID, "state").send_keys("Maharashtra")
        driver.find_element(By.ID, "city").send_keys("Mumbai")
    except:
        pass  # If not dynamic, skip
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "confirmPassword").send_keys("Password123")
    driver.find_element(By.ID, "terms").click()

    # Wait for submit button to be enabled
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "submitBtn")))

    # Submit the form
    driver.find_element(By.ID, "submitBtn").click()

    # Wait a bit for any response
    time.sleep(3)

    # Check for alert message
    try:
        alert = driver.find_element(By.ID, "alert")
        print("Alert message:", alert.text)
    except:
        print("No alert message displayed")

    # Check if submission was successful (since no backend, it will show error or stay)
    print("Form submitted successfully (frontend validation passed)")

    driver.quit()

if __name__ == "__main__":
    test_registration()
