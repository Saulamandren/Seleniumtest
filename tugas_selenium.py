import unittest
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegisterTestCase(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        # Jika TIDAK pakai extension, biarkan dikomentari
        # extension_path = "D:/adblocker.xpi"
        # options.add_extension(extension_path)

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 10)
        self.browser.get("https://automationexercise.com")

        self.email = f"user{random.randint(1000,9999)}@test.com"

    # -----------------------------
    # TEST 1: Home page visible
    # -----------------------------
    def test_1_home_check(self):
        self.assertIn("Automation Exercise", self.browser.title)

    # -----------------------------
    # TEST 2: Click Signup/Login
    # -----------------------------
    def test_2_register_click(self):
        signup_btn = self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
        )
        signup_btn.click()

        heading = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h2[text()='New User Signup!']"))
        )
        self.assertTrue(heading.is_displayed())

    # -----------------------------
    # TEST 3: Signup page visible
    # -----------------------------
    def test_3_signup_page(self):
        self.browser.find_element(By.LINK_TEXT, "Signup / Login").click()

        heading = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h2[text()='New User Signup!']"))
        )
        self.assertIn("New User Signup", heading.text)

    # -----------------------------
    # TEST 4: Fill signup form
    # -----------------------------
    def test_4_signup_fill(self):
        self.browser.find_element(By.LINK_TEXT, "Signup / Login").click()

        self.wait.until(EC.visibility_of_element_located((By.NAME, "name"))).send_keys("Test User")
        self.browser.find_element(By.XPATH, "//input[@data-qa='signup-email']").send_keys(self.email)
        self.browser.find_element(By.XPATH, "//button[@data-qa='signup-button']").click()

        # Account info page
        self.wait.until(EC.visibility_of_element_located((By.ID, "id_gender1"))).click()
        self.browser.find_element(By.ID, "password").send_keys("password123")

        self.browser.find_element(By.ID, "days").send_keys("10")
        self.browser.find_element(By.ID, "months").send_keys("May")
        self.browser.find_element(By.ID, "years").send_keys("2000")

        self.browser.find_element(By.ID, "newsletter").click()
        self.browser.find_element(By.ID, "optin").click()

        self.browser.find_element(By.ID, "first_name").send_keys("Test")
        self.browser.find_element(By.ID, "last_name").send_keys("User")
        self.browser.find_element(By.ID, "address1").send_keys("Jl Testing No 1")
        self.browser.find_element(By.ID, "country").send_keys("India")
        self.browser.find_element(By.ID, "state").send_keys("Test State")
        self.browser.find_element(By.ID, "city").send_keys("Test City")
        self.browser.find_element(By.ID, "zipcode").send_keys("12345")
        self.browser.find_element(By.ID, "mobile_number").send_keys("08123456789")

        self.browser.find_element(By.XPATH, "//button[@data-qa='create-account']").click()

        created = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h2[@data-qa='account-created']"))
        )
        self.assertIn("ACCOUNT CREATED", created.text)

    # -----------------------------
    # TEST 5: Login check
    # -----------------------------
    def test_5_login_check(self):
        self.test_4_signup_fill()

        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@data-qa='continue-button']"))
        ).click()

        logged = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'Logged in as')]"))
        )
        self.assertTrue(logged.is_displayed())

    # -----------------------------
    # TEST 6: Delete account
    # -----------------------------
    def test_6_account_del(self):
        self.test_5_login_check()

        self.browser.find_element(By.LINK_TEXT, "Delete Account").click()

        deleted = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h2[@data-qa='account-deleted']"))
        )
        self.assertIn("ACCOUNT DELETED", deleted.text)

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
