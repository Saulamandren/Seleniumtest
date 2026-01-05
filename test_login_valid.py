import unittest
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginValidTest(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 10)
        self.browser.get("https://automationexercise.com")

        self.email = f"user{random.randint(1000,9999)}@test.com"
        self.password = "password123"

    # --------------------------------
    # POSITIVE TEST:
    # Register → Login → Verify success
    # --------------------------------
    def test_login_valid(self):
        # Go to Signup / Login
        self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
        ).click()

        # Signup
        self.wait.until(EC.visibility_of_element_located((By.NAME, "name"))).send_keys("Test User")
        self.browser.find_element(
            By.XPATH, "//input[@data-qa='signup-email']"
        ).send_keys(self.email)
        self.browser.find_element(
            By.XPATH, "//button[@data-qa='signup-button']"
        ).click()

        # Account info
        self.wait.until(EC.visibility_of_element_located((By.ID, "id_gender1"))).click()
        self.browser.find_element(By.ID, "password").send_keys(self.password)

        self.browser.find_element(By.ID, "days").send_keys("10")
        self.browser.find_element(By.ID, "months").send_keys("May")
        self.browser.find_element(By.ID, "years").send_keys("2000")

        self.browser.find_element(By.ID, "first_name").send_keys("Test")
        self.browser.find_element(By.ID, "last_name").send_keys("User")
        self.browser.find_element(By.ID, "address1").send_keys("Jl Test")
        self.browser.find_element(By.ID, "country").send_keys("India")
        self.browser.find_element(By.ID, "state").send_keys("Test State")
        self.browser.find_element(By.ID, "city").send_keys("Test City")
        self.browser.find_element(By.ID, "zipcode").send_keys("12345")
        self.browser.find_element(By.ID, "mobile_number").send_keys("08123456789")

        self.browser.find_element(
            By.XPATH, "//button[@data-qa='create-account']"
        ).click()

        # Continue
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@data-qa='continue-button']"))
        ).click()

        # Verify login success
        logged_in = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(),'Logged in as')]")
            )
        )
        self.assertTrue(logged_in.is_displayed())

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
