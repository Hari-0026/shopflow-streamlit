
import streamlit as st
from copy import deepcopy
import re


st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="wide"
)


# -------------------- DEFAULT PRODUCTS --------------------

DEFAULT_PRODUCTS = {
    1: {"name": "MILK", "price": 40.0, "stock": 20, "image": "🥛"},
    2: {"name": "EGG", "price": 7.0, "stock": 70, "image": "🥚"},
    3: {"name": "WATER BOTTLE", "price": 20.0, "stock": 50, "image": "💧"},
    4: {"name": "SOFT DRINK", "price": 20.0, "stock": 40, "image": "🥤"},
    5: {"name": "COOKIES", "price": 10.0, "stock": 65, "image": "🍪"},
    6: {"name": "CHIPS", "price": 10.0, "stock": 75, "image": "🥔"}
}


# -------------------- PAGE DESIGN --------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f0fdf4, #effaff);
    color: #173b2b;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

h1, h2, h3, h4, p {
    color: #14532d;
}

.shop-title {
    color: #14532d;
    font-size: 2.35rem;
    font-weight: 850;
    letter-spacing: -1px;
    margin-bottom: 0;
}

.deployed-line {
    color: #28734b;
    font-size: 0.98rem;
    font-weight: 650;
    margin-top: 4px;
    margin-bottom: 8px;
}

.shop-tagline {
    color: #39835c !important;
    font-size: 0.98rem;
    margin-top: 2px;
}

.section-line {
    border: 0;
    border-top: 2px solid #a7e7bd;
    margin: 12px 0 22px 0;
}

.welcome-box {
    background: linear-gradient(120deg, #dcfce7, #e0f2fe);
    border: 1px solid #bbf7d0;
    border-radius: 22px;
    padding: 22px 18px;
    margin: 12px 0 20px 0;
}

.welcome-art {
    font-size: clamp(2.5rem, 9vw, 5rem);
    text-align: center;
    line-height: 1.5;
    padding: 10px 0;
}

.welcome-heading {
    color: #14532d !important;
    text-align: center;
    font-size: 1.65rem;
    font-weight: 800;
    margin: 4px 0 8px 0;
}

.welcome-description {
    color: #315c45 !important;
    text-align: center;
    font-size: 1rem;
    line-height: 1.6;
    margin: 0 auto;
    max-width: 760px;
}

.product-card {
    background: #ffffff;
    border: 1px solid #c8efd6;
    border-radius: 17px;
    padding: 14px 10px 13px 10px;
    text-align: center;
    min-height: 145px;
    box-shadow: 0 3px 12px rgba(20, 83, 45, 0.07);
    margin-bottom: 8px;
}

.product-picture {
    font-size: 3.1rem;
    line-height: 1.4;
    min-height: 68px;
}

.product-name {
    color: #14532d !important;
    font-weight: 800;
    font-size: 1rem;
    margin-top: 4px;
}

.product-info {
    color: #47705b !important;
    font-size: 0.9rem;
    margin-top: 5px;
}

.footer-note {
    text-align: center;
    color: #54806a !important;
    font-size: 0.9rem;
    padding-top: 22px;
}


/* FORM LABELS AND INPUT TEXT */

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stTextArea label {
    color: #14532d !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

div[data-baseweb="input"],
div[data-baseweb="textarea"] {
    background-color: #ffffff !important;
    border: 1px solid #86cfa2 !important;
    border-radius: 10px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
.stTextInput input,
.stNumberInput input {
    background-color: #ffffff !important;
    color: #173b2b !important;
    -webkit-text-fill-color: #173b2b !important;
    caret-color: #14532d !important;
}

input::placeholder,
textarea::placeholder {
    color: #718477 !important;
    -webkit-text-fill-color: #718477 !important;
    opacity: 1 !important;
}

[data-testid="stForm"] {
    border: 1px solid #b7dfc5 !important;
    border-radius: 16px !important;
    background: rgba(255,255,255,0.5) !important;
    padding: 16px !important;
}


/* BUTTON DESIGN */

div.stButton > button,
div.stFormSubmitButton > button {
    border-radius: 11px !important;
    border: 1px solid #86efac !important;
    background: #dcfce7 !important;
    color: #14532d !important;
    font-weight: 700 !important;
    min-height: 2.55rem;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    border-color: #38bdf8 !important;
    background: #e0f2fe !important;
    color: #075985 !important;
}

div.stButton > button[kind="primary"],
div.stFormSubmitButton > button[kind="primary"] {
    background: #166534 !important;
    border-color: #166534 !important;
    color: #ffffff !important;
}

div.stButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover {
    background: #15803d !important;
    border-color: #15803d !important;
    color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)


# -------------------- SESSION DATA --------------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "customer_products" not in st.session_state:
    st.session_state.customer_products = None

if "customer_cart" not in st.session_state:
    st.session_state.customer_cart = {}

if "admin_products" not in st.session_state:
    st.session_state.admin_products = None

if "next_product_id" not in st.session_state:
    st.session_state.next_product_id = 7

if "selected_customer_product" not in st.session_state:
    st.session_state.selected_customer_product = None

if "selected_admin_product" not in st.session_state:
    st.session_state.selected_admin_product = None

if "checkout_done" not in st.session_state:
    st.session_state.checkout_done = False


def money(value):
    return f"₹{value:,.2f}"


def show_header(subtitle):

    st.markdown(
        '<div class="shop-title">ShopFlow</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="deployed-line">— Deployed by Hari</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="shop-tagline">{subtitle}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<hr class="section-line">',
        unsafe_allow_html=True
    )


def reset_customer_session():

    st.session_state.customer_products = None
    st.session_state.customer_cart = {}
    st.session_state.selected_customer_product = None
    st.session_state.checkout_done = False


def reset_admin_session():

    st.session_state.admin_products = None
    st.session_state.selected_admin_product = None


def go_home():

    reset_customer_session()
    reset_admin_session()

    st.session_state.page = "home"


def start_customer():

    st.session_state.customer_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.customer_cart = {}
    st.session_state.selected_customer_product = None
    st.session_state.checkout_done = False

    st.session_state.page = "customer"


def start_admin():

    st.session_state.admin_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.selected_admin_product = None
    st.session_state.next_product_id = 7

    st.session_state.page = "admin"


# -------------------- PRODUCT GRID --------------------

def product_grid(products, mode):

    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    columns = st.columns(3)

    for index, product_id in enumerate(product_ids):

        item = products[product_id]

        with columns[index % 3]:

            card_html = (
                '<div class="product-card">'
                f'<div class="product-picture">{item.get("image", "❔")}</div>'
                f'<div class="product-name">{item["name"]}</div>'
                f'<div class="product-info">{money(item["price"])}</div>'
                f'<div class="product-info">Available stock: {item["stock"]}</div>'
                '</div>'
            )

            st.markdown(card_html, unsafe_allow_html=True)

            if mode == "customer":

                if st.button(
                    "Select product",
                    key=f"customer_select_{product_id}",
                    use_container_width=True
                ):

                    st.session_state.selected_customer_product = product_id
                    st.session_state.page = "customer_add"
                    st.rerun()

            elif mode == "admin":

                if st.button(
                    "Select product",
                    key=f"admin_select_{product_id}",
                    use_container_width=True
                ):

                    st.session_state.selected_admin_product = product_id
                    st.rerun()


# -------------------- CUSTOMER ADD CONFIRMATION --------------------

@st.dialog("Confirm adding to cart")
def confirm_add_dialog(product_id, quantity):

    products = st.session_state.customer_products
    item = products[product_id]

    st.write(f"**Product:** {item['name']}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Total amount:** {money(item['price'] * quantity)}")

    st.write("Do you want to add this product to your cart?")

    left, right = st.columns(2)

    with left:

        if st.button("Cancel", use_container_width=True):

            st.session_state.selected_customer_product = None
            st.rerun()

    with right:

        if st.button(
            "Confirm",
            type="primary",
            use_container_width=True
        ):

            if quantity <= item["stock"]:

                st.session_state.customer_cart[product_id] = (
                    st.session_state.customer_cart.get(product_id, 0)
                    + quantity
                )

                item["stock"] -= quantity

                st.session_state.selected_customer_product = None
                st.session_state.page = "customer"

                st.session_state.add_message = (
                    f"{quantity} {item['name']} added to your cart."
                )

            st.rerun()


# -------------------- ADMIN CONFIRMATION --------------------

@st.dialog("Confirm product change")
def confirm_admin_dialog(action, product_id, new_value=None):

    products = st.session_state.admin_products
    item = products[product_id]

    if action == "delete":

        st.write(f"Delete **{item['name']}** from the product list?")
        st.warning("This product will be removed from this admin session.")

    elif action == "price":

        st.write(f"Update the price of **{item['name']}**?")
        st.write(f"Previous price: **{money(item['price'])}**")
        st.write(f"New price: **{money(new_value)}**")

    elif action == "stock":

        st.write(f"Update the stock of **{item['name']}**?")
        st.write(f"Previous stock: **{item['stock']}**")
        st.write(f"New stock: **{new_value}**")

    left, right = st.columns(2)

    with left:

        if st.button("Cancel", use_container_width=True):
            st.rerun()

    with right:

        if st.button(
            "Confirm",
            type="primary",
            use_container_width=True
        ):

            if action == "delete":
                del products[product_id]

            elif action == "price":
                products[product_id]["price"] = float(new_value)

            elif action == "stock":
                products[product_id]["stock"] = int(new_value)

            st.session_state.selected_admin_product = None
            st.session_state.admin_message = (
                "Product details updated successfully."
            )

            st.rerun()


# -------------------- WELCOME PAGE --------------------

if st.session_state.page == "home":

    st.markdown(
        '<div class="shop-title">ShopFlow – Python</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="deployed-line">— Deployed by Hari</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="shop-tagline">A simple grocery store management project</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<hr class="section-line">',
        unsafe_allow_html=True
    )

    welcome_html = (
        '<div class="welcome-box">'
        '<div class="welcome-art">🧺<br>🥬　🍎　🥛　🥖</div>'
        '<div class="welcome-heading">Welcome to ShopFlow</div>'
        '<p class="welcome-description">'
        'ShopFlow is a beginner-level Python project created to practise '
        'Python fundamentals. This web application is a demonstration of '
        'my original console-based project, redesigned using Streamlit.'
        '</p></div>'
    )

    st.markdown(welcome_html, unsafe_allow_html=True)

    st.subheader("Choose your preference")

    first, second, third = st.columns(3)

    with first:

        if st.button(
            "🛒 Customer",
            type="primary",
            use_container_width=True
        ):

            start_customer()
            st.rerun()

    with second:

        if st.button(
            "🧑‍💼 Admin",
            use_container_width=True
        ):

            start_admin()
            st.rerun()

    with third:

        if st.button(
            "🚪 Exit",
            use_container_width=True
        ):

            st.session_state.page = "exit"
            st.rerun()

    st.markdown(
        '<div class="footer-note">Designed &amp; Deployed by Hari</div>',
        unsafe_allow_html=True
    )


# -------------------- EXIT PAGE --------------------

elif st.session_state.page == "exit":

    show_header("Thank you for visiting")

    st.success("Thank you for visiting ShopFlow!")

    if st.button("Back to Home", type="primary"):

        st.session_state.page = "home"
        st.rerun()


# -------------------- CUSTOMER MAIN MENU --------------------

elif st.session_state.page == "customer":

    show_header("Fresh choices. Simple shopping.")

    cart_count = sum(st.session_state.customer_cart.values())

    st.caption(f"Items in cart: {cart_count}")

    if "add_message" in st.session_state:

        st.success(st.session_state.add_message)
        del st.session_state.add_message

    st.subheader("Customer Menu")

    one, two, three = st.columns(3)

    with one:

        if st.button("View Products", use_container_width=True):

            st.session_state.page = "customer_view"
            st.rerun()

    with two:

        if st.button("Search Product", use_container_width=True):

            st.session_state.page = "customer_search"
            st.rerun()

    with three:

        if st.button("Add to Cart", use_container_width=True):

            st.session_state.page = "customer_add"
            st.rerun()

    if st.button("View Cart", use_container_width=True):

        st.session_state.page = "cart"
        st.rerun()

    if st.button("Back to Main Menu"):

        go_home()
        st.rerun()

    st.markdown(
        '<hr class="section-line">',
        unsafe_allow_html=True
    )

    st.subheader("Available Products")

    product_grid(st.session_state.customer_products, "view")


# -------------------- CUSTOMER VIEW PRODUCTS --------------------

elif st.session_state.page == "customer_view":

    show_header("Customer / View Products")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    st.subheader("Our Products")

    product_grid(st.session_state.customer_products, "view")


# -------------------- CUSTOMER SEARCH PRODUCT --------------------

elif st.session_state.page == "customer_search":

    show_header("Customer / Search Product")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    st.subheader("Choose a product from the list")

    st.caption(
        "Browse the product cards and select the item you want to add."
    )

    product_grid(st.session_state.customer_products, "customer")


# -------------------- CUSTOMER ADD TO CART --------------------

elif st.session_state.page == "customer_add":

    show_header("Customer / Add to Cart")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.session_state.selected_customer_product = None
        st.rerun()

    st.subheader("Choose a product")

    products = st.session_state.customer_products

    product_grid(products, "customer")

    selected_id = st.session_state.selected_customer_product

    if selected_id is not None and selected_id in products:

        item = products[selected_id]

        st.markdown(
            '<hr class="section-line">',
            unsafe_allow_html=True
        )

        st.subheader(f"Add {item['name']}")

        if item["stock"] <= 0:

            st.error("This product is currently out of stock.")

        else:

            quantity = st.number_input(
                "Choose quantity",
                min_value=1,
                max_value=int(item["stock"]),
                value=1,
                step=1,
                key=f"add_quantity_{selected_id}"
            )

            st.write(
                f"Total: **{money(item['price'] * quantity)}**"
            )

            if st.button("Continue", type="primary"):

                confirm_add_dialog(selected_id, int(quantity))


# -------------------- CUSTOMER CART --------------------

elif st.session_state.page == "cart":

    show_header("Customer / Your Cart")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    products = st.session_state.customer_products
    cart = st.session_state.customer_cart

    st.subheader("Your Shopping Cart")

    if not cart:

        st.info("Your cart is empty.")

    else:

        grand_total = 0

        for product_id in list(cart.keys()):

            if product_id not in products:
                continue

            item = products[product_id]
            quantity = cart[product_id]
            line_total = item["price"] * quantity

            grand_total += line_total

            with st.container(border=True):

                st.markdown(f"**{item['name']}**")

                st.write(f"Unit price: {money(item['price'])}")
                st.write(f"Quantity: {quantity}")
                st.write(f"Line total: **{money(line_total)}**")

                minus, plus, remove = st.columns(3)

                with minus:

                    if st.button(
                        "− 1",
                        key=f"minus_{product_id}",
                        use_container_width=True
                    ):

                        if cart[product_id] > 1:
                            cart[product_id] -= 1

                        else:
                            del cart[product_id]

                        item["stock"] += 1
                        st.rerun()

                with plus:

                    if st.button(
                        "+ 1",
                        key=f"plus_{product_id}",
                        use_container_width=True
                    ):

                        if item["stock"] > 0:

                            cart[product_id] += 1
                            item["stock"] -= 1

                        else:
                            st.warning("No more stock available.")

                        st.rerun()

                with remove:

                    if st.button(
                        "Remove",
                        key=f"remove_{product_id}",
                        use_container_width=True
                    ):

                        item["stock"] += cart[product_id]
                        del cart[product_id]
                        st.rerun()

        st.markdown("---")

        st.subheader(f"Grand Total: {money(grand_total)}")

        if st.button(
            "Complete Order",
            type="primary",
            use_container_width=True
        ):

            st.session_state.page = "checkout"
            st.rerun()


# -------------------- CHECKOUT --------------------

elif st.session_state.page == "checkout":

    show_header("Customer / Checkout")

    if st.bu