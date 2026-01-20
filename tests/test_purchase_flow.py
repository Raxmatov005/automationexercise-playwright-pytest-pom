import allure
from pages.home_page import HomePage
from pages.auth_page import AuthPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@allure.feature("E2E Purchase Flow")
@allure.story("Register -> Add 2 products -> Verify cart -> Checkout -> Pay")
def test_full_purchase_flow(page, base_url):
    home = HomePage(page, base_url)
    auth = AuthPage(page, base_url)
    products = ProductsPage(page, base_url)
    cart = CartPage(page, base_url)
    checkout = CheckoutPage(page, base_url)

    with allure.step("Open home page"):
        home.open()

    with allure.step("Go to Signup/Login"):
        home.go_to_signup_login()

    with allure.step("Register new user"):
        auth.register_new_user(name="Soxibjon QA")

    with allure.step("Open Products and add 2 items to cart"):
        products.open()
        products.add_first_n_products_to_cart(n=2)

    with allure.step("Verify cart has at least 2 items"):
        cart.verify_cart_has_at_least_n_items(n=2)

    with allure.step("Proceed to checkout"):
        cart.proceed_to_checkout()

    with allure.step("Verify checkout page and place order"):
        checkout.verify_checkout_page()
        checkout.place_order(comment="E2E automation test order")

    with allure.step("Fill payment details and pay"):
        checkout.pay()

    with allure.step("Verify order placed successfully"):
        checkout.verify_order_success()
