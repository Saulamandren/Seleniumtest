import unittest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginInvalidTest(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 10)
        self.browser.get("https://automationexercise.com")

    # --------------------------------
    # NEGATIVE TEST:
    # Login with incorrect email/password
    # --------------------------------
    def test_login_invalid(self):
        # Click Signup / Login
        self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))
        ).click()

        # Verify login section visible
        login_heading = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[text()='Login to your account']")
            )
        )
        self.assertTrue(login_heading.is_displayed())

        # Input WRONG email & password
        self.browser.find_element(
            By.XPATH, "//input[@data-qa='login-email']"
        ).send_keys("wrongemail@test.com")

        self.browser.find_element(
            By.XPATH, "//input[@data-qa='login-password']"
        ).send_keys("wrongpassword")

        # Click Login
        self.browser.find_element(
            By.XPATH, "//button[@data-qa='login-button']"
        ).click()

        # Verify error message
        error_message = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[text()='Your email or password is incorrect!']")
            )
        )

        self.assertIn("Your email or password is incorrect", error_message.text)

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
