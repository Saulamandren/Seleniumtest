import unittest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegisterExistingEmailTest(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 10
        )
        self.browser.get("https://automationexercise.com")

    # --------------------------------
    # NEGATIVE TEST:
    # Register with existing email
    # --------------------------------
    def test_register_existing_email(self):
        # Click Signup / Login
        self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
        ).click()

        # Verify signup section visible
        heading = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[text()='New User Signup!']")
            )
        )
        self.assertTrue(heading.is_displayed())

        # Input name & EXISTING email
        self.browser.find_element(By.NAME, "name").send_keys("Existing User")
        self.browser.find_element(
            By.XPATH, "//input[@data-qa='signup-email']"
        ).send_keys("test@test.com")  # email sudah terdaftar

        # Click Signup
        self.browser.find_element(
            By.XPATH, "//button[@data-qa='signup-button']"
        ).click()

        # Verify error message
        error_message = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[text()='Email Address already exist!']")
            )
        )

        self.assertIn("Email Address already exist", error_message.text)

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
