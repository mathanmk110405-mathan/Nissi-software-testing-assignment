
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://practicesoftwaretesting.com/"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    browser.quit()


# TEST 1: Open homepage
def test_01_open_homepage(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)
    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    assert "Practice Software Testing" in driver.title


# TEST 2: Verify homepage content
def test_02_verify_homepage_content(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)
    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    page_text = driver.find_element(By.TAG_NAME, "body").text
    assert len(page_text.strip()) > 0


# TEST 3: Verify search box
def test_03_verify_search_box(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    search_box = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[placeholder*='Search']")
        )
    )

    assert search_box.is_displayed()


# TEST 4: Search for a product
def test_04_search_product(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    search_box = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[placeholder*='Search']")
        )
    )

    search_box.clear()
    search_box.send_keys("hammer")
    search_box.send_keys(Keys.ENTER)

    wait.until(
        lambda d: "hammer" in d.find_element(
            By.TAG_NAME, "body"
        ).text.lower()
    )

    assert "hammer" in driver.find_element(
        By.TAG_NAME, "body"
    ).text.lower()


# TEST 5: Verify products are displayed
def test_05_verify_products_display(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    products = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "a.card")
        )
    )

    assert len(products) > 0


# TEST 6: Open product details
def test_06_open_product_details(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    product = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a.card")
        )
    )

    product.click()

    heading = wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "h1")
        )
    )

    assert len(heading.text.strip()) > 0


def test_07_verify_add_to_cart_button(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    product = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.card"))
    )
    product.click()

    add_to_cart = wait.until(
        EC.presence_of_element_located((By.ID, "btn-add-to-cart"))
    )

    print("Button displayed:", add_to_cart.is_displayed())
    print("Button enabled:", add_to_cart.is_enabled())

    assert add_to_cart.is_displayed()


def test_08_inspect_cart_element(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)
    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    print("\n--- CART RELATED LINKS ---")

    for element in driver.find_elements(By.TAG_NAME, "a"):
        text = element.text.strip()
        href = element.get_attribute("href") or ""
        aria = element.get_attribute("aria-label") or ""

        if "cart" in (text + href + aria).lower():
            print(
                "TEXT:", text,
                "| HREF:", href,
                "| ARIA:", aria
            )

    print("\n--- CART RELATED BUTTONS ---")

    for element in driver.find_elements(By.TAG_NAME, "button"):
        text = element.text.strip()
        aria = element.get_attribute("aria-label") or ""

        if "cart" in (text + aria).lower():
            print("TEXT:", text, "| ARIA:", aria)

    assert True

def test_09_inspect_product_buttons(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    product = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.card"))
    )

    product.click()

    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    print("\n--- PRODUCT PAGE BUTTONS ---")

    for element in driver.find_elements(By.TAG_NAME, "button"):
        print("TEXT:", element.text)
        print("ID:", element.get_attribute("id"))
        print("DATA-TEST:", element.get_attribute("data-test"))

    print("\nPRODUCT PAGE URL:", driver.current_url)
    assert driver.current_url != BASE_URL

def test_10_inspect_quantity_controls(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    product = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.card"))
    )
    product.click()

    wait.until(
        EC.presence_of_element_located((By.ID, "btn-increase-quantity"))
    )

    print("\n--- QUANTITY CONTROL DETAILS ---")

    for element_id in [
        "btn-decrease-quantity",
        "btn-increase-quantity",
        "btn-add-to-cart"
    ]:
        element = driver.find_element(By.ID, element_id)

        print("ID:", element_id)
        print("Displayed:", element.is_displayed())
        print("Enabled:", element.is_enabled())
        print("Disabled attribute:", element.get_attribute("disabled"))

    print("\n--- NUMBER INPUTS ---")

    for element in driver.find_elements(By.TAG_NAME, "input"):
        print(
            "Type:", element.get_attribute("type"),
            "Value:", element.get_attribute("value")
        )

    assert True