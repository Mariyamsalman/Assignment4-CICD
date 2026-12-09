
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


# ---------- HELPER FUNCTIONS ----------

def login(driver, wait, username="standard_user",
          password="secret_sauce"):

    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )


def add_product(driver, product_name):

    products = driver.find_elements(
        By.CLASS_NAME, "inventory_item"
    )

    for product in products:
        name = product.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

        if name == product_name:
            product.find_element(
                By.CLASS_NAME, "btn_inventory"
            ).click()
            return

    raise AssertionError(f"Product not found: {product_name}")


def get_price(price_text):
    return float(price_text.replace("$", "").strip())


def open_cart(driver, wait):
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_list")
        )
    )


def checkout_information(driver, wait):
    driver.find_element(By.ID, "checkout").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    )

    driver.find_element(By.ID, "first-name").send_keys("Mariyam")
    driver.find_element(By.ID, "last-name").send_keys("Salman")
    driver.find_element(By.ID, "postal-code").send_keys("75300")

    driver.find_element(By.ID, "continue").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_list")
        )
    )


# ---------- TC01: VALID LOGIN ----------

def test_TC01_valid_login(driver, wait):
    login(driver, wait)
    inventory = driver.find_element(By.CLASS_NAME, "inventory_list")
    assert inventory.is_displayed()
    assert "inventory" in driver.current_url
    assert 1 == 2

# ---------- TC02: INVALID PASSWORD ----------

def test_TC02_invalid_password(driver, wait):

    driver.find_element(By.ID, "user-name").send_keys(
        "standard_user"
    )

    driver.find_element(By.ID, "password").send_keys(
        "wrong_password"
    )

    driver.find_element(By.ID, "login-button").click()

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "error-message-container")
        )
    )

    assert error.is_displayed()
    assert "Username and password do not match" in error.text
    assert driver.current_url == BASE_URL
    assert driver.find_element(By.ID, "login-button").is_displayed()


# ---------- TC03: ADD PRODUCT TO CART ----------

def test_TC03_add_product_to_cart(driver, wait):

    login(driver, wait)

    product_name = "Sauce Labs Backpack"

    add_product(driver, product_name)

    open_cart(driver, wait)

    cart_names = [
        item.text for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    quantity = driver.find_element(
        By.CLASS_NAME, "cart_quantity"
    ).text

    assert product_name in cart_names
    assert quantity == "1"


# ---------- TC04: ADD AND REMOVE PRODUCT ----------

def test_TC04_remove_product_from_cart(driver, wait):

    login(driver, wait)

    add_product(driver, "Sauce Labs Backpack")

    open_cart(driver, wait)

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    remaining_items = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    assert len(remaining_items) == 0


# ---------- TC05: CHECKOUT WITH MISSING FIELD ----------

def test_TC05_checkout_missing_field(driver, wait):

    login(driver, wait)

    add_product(driver, "Sauce Labs Backpack")

    open_cart(driver, wait)

    driver.find_element(By.ID, "checkout").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    )

    # Leave first name empty
    driver.find_element(By.ID, "last-name").send_keys("Salman")
    driver.find_element(By.ID, "postal-code").send_keys("75300")

    driver.find_element(By.ID, "continue").click()

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "error-message-container")
        )
    )

    assert "First Name is required" in error.text
    assert "checkout-step-one" in driver.current_url


# ---------- TC06: COMPLETE CHECKOUT ----------

def test_TC06_complete_checkout(driver, wait):

    login(driver, wait)

    add_product(driver, "Sauce Labs Backpack")

    open_cart(driver, wait)

    checkout_information(driver, wait)

    driver.find_element(By.ID, "finish").click()

    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.is_displayed()
    assert "Thank you for your order" in confirmation.text


# ---------- TC07: LOCKED OUT ACCOUNT ----------

def test_TC07_locked_out_account(driver, wait):

    driver.find_element(By.ID, "user-name").send_keys(
        "locked_out_user"
    )

    driver.find_element(By.ID, "password").send_keys(
        "secret_sauce"
    )

    driver.find_element(By.ID, "login-button").click()

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "error-message-container")
        )
    )

    assert "locked out" in error.text.lower()
    assert driver.current_url == BASE_URL
    assert driver.find_element(By.ID, "login-button").is_displayed()


# ---------- TC08: LOGIN AND LOGOUT ----------

def test_TC08_login_logout(driver, wait):

    login(driver, wait)

    driver.find_element(
        By.ID, "react-burger-menu-btn"
    ).click()

    logout = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "logout_sidebar_link")
        )
    )

    logout.click()

    login_button = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "login-button")
        )
    )

    assert login_button.is_displayed()
    assert driver.current_url == BASE_URL


# ---------- TC09: PRODUCT DETAILS ----------

# ---------- TC09: PRODUCT DETAILS ----------

def test_TC09_product_details(driver, wait):
    login(driver, wait)

    product_name = "Sauce Labs Backpack"

    # Find the product using its visible name
    product = wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, product_name)
        )
    )

    # Get the product price from the inventory page
    inventory_price = product.find_element(
        By.XPATH,
        "./ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']"
    ).text

    # Open product details
    product.click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_details_name")
        )
    )

    detail_name = driver.find_element(
        By.CLASS_NAME, "inventory_details_name"
    ).text

    detail_price = driver.find_element(
        By.CLASS_NAME, "inventory_details_price"
    ).text

    # Verify product name and price
    assert detail_name == product_name
    assert detail_price == inventory_price
# ---------- TC10: SORT PRICE LOW TO HIGH ----------

def test_TC10_sort_price_low_to_high(driver, wait):

    login(driver, wait)

    sort_dropdown = driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    )

    from selenium.webdriver.support.ui import Select

    Select(sort_dropdown).select_by_value("lohi")

    wait.until(
        lambda d: d.find_elements(
            By.CLASS_NAME, "inventory_item"
        )[0].find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text == "$7.99"
    )

    displayed_prices = [
        get_price(price.text)
        for price in driver.find_elements(
            By.CLASS_NAME, "inventory_item_price"
        )
    ]

    assert displayed_prices == sorted(displayed_prices)
    assert len(displayed_prices) == 6


# ---------- TC11: SORT NAME Z TO A ----------

def test_TC11_sort_name_Z_to_A(driver, wait):

    login(driver, wait)

    from selenium.webdriver.support.ui import Select

    sort_dropdown = driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    )

    Select(sort_dropdown).select_by_value("za")

    wait.until(
        lambda d: d.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )[0].text == "Test.allTheThings() T-Shirt (Red)"
    )

    displayed_names = [
        item.text for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    assert displayed_names == sorted(
        displayed_names, key=str.casefold, reverse=True
    )
    assert len(displayed_names) == 6


# ---------- TC12: ADD TWO PRODUCTS ----------

def test_TC12_add_two_products(driver, wait):

    login(driver, wait)

    product1 = "Sauce Labs Backpack"
    product2 = "Sauce Labs Bike Light"

    add_product(driver, product1)
    add_product(driver, product2)

    badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    open_cart(driver, wait)

    cart_names = [
        item.text for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    assert badge == "2"
    assert product1 in cart_names
    assert product2 in cart_names
    assert len(cart_names) == 2


# ---------- TC13: CONTINUE SHOPPING ----------

def test_TC13_continue_shopping(driver, wait):

    login(driver, wait)

    product_name = "Sauce Labs Backpack"

    add_product(driver, product_name)

    open_cart(driver, wait)

    driver.find_element(By.ID, "continue-shopping").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )

    badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    open_cart(driver, wait)

    cart_names = [
        item.text for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    assert product_name in cart_names
    assert badge == "1"


# ---------- TC14: CHECKOUT PRICE CALCULATION ----------

def test_TC14_checkout_price_calculation(driver, wait):

    login(driver, wait)

    product1 = "Sauce Labs Backpack"
    product2 = "Sauce Labs Bike Light"

    add_product(driver, product1)
    add_product(driver, product2)

    open_cart(driver, wait)

    checkout_information(driver, wait)

    prices = [
        get_price(item.text)
        for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_price"
        )
    ]

    displayed_subtotal = get_price(
        driver.find_element(
            By.CLASS_NAME, "summary_subtotal_label"
        ).text.split("$")[-1]
    )

    displayed_tax = get_price(
        driver.find_element(
            By.CLASS_NAME, "summary_tax_label"
        ).text.split("$")[-1]
    )

    displayed_total = get_price(
        driver.find_element(
            By.CLASS_NAME, "summary_total_label"
        ).text.split("$")[-1]
    )

    expected_subtotal = sum(prices)

    assert len(prices) == 2
    assert abs(displayed_subtotal - expected_subtotal) < 0.001
    assert abs(displayed_total -
               (displayed_subtotal + displayed_tax)) < 0.001


# ---------- TC15: CANCEL CHECKOUT ----------

def test_TC15_cancel_checkout(driver, wait):

    login(driver, wait)

    product_name = "Sauce Labs Backpack"

    add_product(driver, product_name)

    open_cart(driver, wait)

    driver.find_element(By.ID, "checkout").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    )

    driver.find_element(By.ID, "cancel").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_list")
        )
    )

    cart_names = [
        item.text for item in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    assert product_name in cart_names
    assert len(cart_names) == 1
