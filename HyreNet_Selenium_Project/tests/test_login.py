import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def setup():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://app.hyrenet.in/")
    yield driver
    driver.quit()

def test_login_valid_credentials(setup):
    driver = setup
    wait = WebDriverWait(driver, 20)

    email = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@type='email']"))
    )
    email.send_keys("hyrenet+bugathon@guvi.in")

    password = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@type='password']"))
    )
    password.send_keys("hyrenettest@123")

    sign_in = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button"))
    )
    sign_in.click()

    time.sleep(5)

    assert "hyrenet" in driver.current_url
