import unittest
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PlaceOrderRegisterCheckoutTest(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 25)
        self.browser.get("https://automationexercise.com")

        self.email = f"user{random.randint(1000,9999)}@test.com"
        self.password = "password123"

    def test_place_order_register_checkout(self):
        # Tunggu homepage
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//img[@alt='Website for automation practice']")
            )
        )

        # Add product ke cart (JS click)
        add_to_cart = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//a[contains(text(),'Add to cart')])[1]")
            )
        )
        self.browser.execute_script("arguments[0].click();", add_to_cart)

        # View Cart
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//u[text()='View Cart']"))
        ).click()

        # Proceed to Checkout
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[text()='Proceed To Checkout']"))
        ).click()

        # Register / Login
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//u[text()='Register / Login']"))
        ).click()

        # Signup
        self.wait.until(EC.visibility_of_element_located((By.NAME, "name"))).send_keys("Test User")
        self.browser.find_element(By.XPATH, "//input[@data-qa='signup-email']").send_keys(self.email)
        self.browser.find_element(By.XPATH, "//button[@data-qa='signup-button']").click()

        # Account info
        self.wait.until(EC.visibility_of_element_located((By.ID, "id_gender1"))).click()
        self.browser.find_element(By.ID, "password").send_keys(self.password)

        self.browser.find_element(By.ID, "days").send_keys("10")
        self.browser.find_element(By.ID, "months").send_keys("May")
        self.browser.find_element(By.ID, "years").send_keys("2000")

        self.browser.find_element(By.ID, "first_name").send_keys("Test")
        self.browser.find_element(By.ID, "last_name").send_keys("User")
        self.browser.find_element(By.ID, "address1").send_keys("Jl Testing")
        self.browser.find_element(By.ID, "country").send_keys("India")
        self.browser.find_element(By.ID, "state").send_keys("Test State")
        self.browser.find_element(By.ID, "city").send_keys("Test City")
        self.browser.find_element(By.ID, "zipcode").send_keys("12345")
        self.browser.find_element(By.ID, "mobile_number").send_keys("08123456789")

        # ===============================
        # 🔥 CREATE ACCOUNT (JS CLICK ONLY)
        # ===============================
        create_account_btn = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[@data-qa='create-account']")
            )
        )

        self.browser.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            create_account_btn
        )
        time.sleep(1)
        self.browser.execute_script(
            "arguments[0].click();",
            create_account_btn
        )

        # Continue
        continue_btn = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//a[@data-qa='continue-button']")
            )
        )
        self.browser.execute_script("arguments[0].click();", continue_btn)

        # Verify logged in
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(),'Logged in as')]")
            )
        )

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
