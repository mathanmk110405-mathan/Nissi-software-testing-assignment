
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://practicesoftwaretesting.com/")

    wait = WebDriverWait(driver, 20)

    product = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.card"))
    )
    product.click()

    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    print("\n--- PRODUCT PAGE INPUTS ---")
    for element in driver.find_elements(By.TAG_NAME, "input"):
        print(
            "TYPE:", element.get_attribute("type"),
            "| ID:", element.get_attribute("id"),
            "| NAME:", element.get_attribute("name"),
            "| VALUE:", element.get_attribute("value")
        )

    print("\n--- PRODUCT PAGE LINKS ---")
    for element in driver.find_elements(By.TAG_NAME, "a"):
        text = element.text.strip()
        href = element.get_attribute("href")
        if text or (href and any(
            word in href.lower() for word in ["cart", "product"]
        )):
            print("TEXT:", text, "| HREF:", href)

    print("\n--- PRODUCT PAGE ALL CLICKABLE ELEMENTS ---")
    for element in driver.find_elements(
        By.CSS_SELECTOR, "button, [role='button'], select"
    ):
        print(
            "TAG:", element.tag_name,
            "| TEXT:", element.text.strip(),
            "| ID:", element.get_attribute("id"),
            "| DATA-TEST:", element.get_attribute("data-test")
        )

finally:
    driver.quit()
