import unittest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AllProductsTest(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.browser = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.browser, 20)
        self.browser.get("https://automationexercise.com")

    def test_verify_all_products_and_detail(self):
        # Tunggu homepage siap
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//img[@alt='Website for automation practice']")
            )
        )

        # Klik Products (selector stabil)
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[@href='/products']")
            )
        ).click()

        # Verifikasi ALL PRODUCTS page
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[text()='All Products']")
            )
        )

        # Pastikan daftar produk muncul
        products = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "features_items")
            )
        )
        self.assertTrue(products.is_displayed())

        # Ambil tombol View Product pertama
        view_product = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//a[contains(text(),'View Product')])[1]")
            )
        )

        # 🔑 SCROLL agar tidak tertutup iklan
        self.browser.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            view_product
        )
        time.sleep(1)

        # 🔑 KLIK via JavaScript (ANTI iframe iklan)
        self.browser.execute_script("arguments[0].click();", view_product)

        # Verifikasi halaman detail produk
        product_info = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "product-information")
            )
        )
        self.assertTrue(product_info.is_displayed())

        # Verifikasi detail produk
        self.assertTrue(self.browser.find_element(By.TAG_NAME, "h2").is_displayed())
        self.assertTrue(self.browser.find_element(By.XPATH, "//span/span").is_displayed())
        self.assertTrue(self.browser.find_element(By.XPATH, "//p[b='Availability:']").is_displayed())
        self.assertTrue(self.browser.find_element(By.XPATH, "//p[b='Condition:']").is_displayed())
        self.assertTrue(self.browser.find_element(By.XPATH, "//p[b='Brand:']").is_displayed())

    def tearDown(self):
        time.sleep(2)
        self.browser.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
