
import streamlit as st
from copy import deepcopy
import re


st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="wide"
)


# -------------------- PRODUCT INFORMATION --------------------

BASKET_IMAGE = (
    "https://commons.wikimedia.org/wiki/Special:FilePath/Food_basket.jpg"
)

MILK_IMAGE = (
    "https://commons.wikimedia.org/wiki/Special:FilePath/Glass_milk_bottles.jpg"
)

COLA_IMAGE = (
    "https://www.coca-cola.com/content/dam/onexp/us/en/brands/"
    "coca-cola-original/en_coca-cola-original-taste-20-oz_750x750_v1.jpg"
)

CHIPS_IMAGE = (
    "https://i5.walmartimages.com/seo/Lay-s-Potato-Chips-Classic-"
    "1-5-Ounce-Pack-of-64_3b88047a-b176-476c-b2a5-"
    "1e6a2fad7a4a.8444c04b5cd8a1af6608588e59c90bb6.jpeg"
)


DEFAULT_PRODUCTS = {
    1: {
        "name": "MILK",
        "price": 40.0,
        "stock": 20,
        "image": MILK_IMAGE
    },

    2: {
        "name": "EGG",
        "price": 7.0,
        "stock": 70,
        "image": "🥚"
    },

    3: {
        "name": "WATER BOTTLE",
        "price": 20.0,
        "stock": 50,
        "image": "💧"
    },

    4: {
        "name": "SOFT DRINK",
        "price": 20.0,
        "stock": 40,
        "image": COLA_IMAGE
    },

    5: {
        "name": "COOKIES",
        "price": 10.0,
        "stock": 65,
        "image": "🍪"
    },

    6: {
        "name": "CHIPS",
        "price": 10.0,
        "stock": 75,
        "image": CHIPS_IMAGE
    }
}


# -------------------- PAGE DESIGN --------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f0fdf4, #eaf8ff);
    color: #173b2b;
}

.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #14532d !important;
}

p, label {
    color: #285d40;
}

.shop-title {
    color: #14532d !important;
    font-size: 2.4rem;
    font-weight: 850;
    letter-spacing: -1px;
    margin-bottom: 0;
}

.deployed-line {
    color: #28734b !important;
    font-size: 1rem;
    font-weight: 700;
    margin-top: 3px;
}

.shop-tagline {
    color: #397b58 !important;
    font-size: 1rem;
    margin-top: 7px;
}

.section-line {
    border: none;
    border-top: 2px solid #a7e7bd;
    margin: 18px 0 25px 0;
}

.welcome-box {
    background: linear-gradient(120deg, #dcfce7, #e0f2fe);
    border: 1px solid #a7e7bd;
    border-radius: 22px;
    padding: 20px;
    margin: 15px 0 25px 0;
}

.welcome-heading {
    color: #14532d !important;
    font-size: 1.8rem;
    font-weight: 850;
    text-align: center;
    margin-top: 12px;
}

.welcome-description {
    color: #315c45 !important;
    text-align: center;
    line-height: 1.7;
    font-size: 1rem;
    max-width: 750px;
    margin: auto;
}

.product-card {
    background: #ffffff;
    border: 1px solid #b9e8ca;
    border-radius: 17px;
    padding: 13px;
    text-align: center;
    min-height: 190px;
    box-shadow: 0 3px 12px rgba(20, 83, 45, 0.07);
}

.product-image-area {
    height: 125px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.product-image-area img {
    max-height: 115px;
    max-width: 100%;
    object-fit: contain;
}

.product-emoji {
    font-size: 4rem;
}

.product-name {
    color: #14532d !important;
    font-weight: 850;
    font-size: 1rem;
    margin-top: 7px;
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
    padding-top: 25px;
}


/* FORM LABELS */

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stTextArea label {
    color: #14532d !important;
    font-weight: 750 !important;
    opacity: 1 !important;
}


/* INPUT BOXES */

div[data-baseweb="input"],
div[data-baseweb="textarea"] {
    background: #ffffff !important;
    border: 1px solid #86cfa2 !important;
    border-radius: 10px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
.stTextInput input,
.stNumberInput input {
    background: #ffffff !important;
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
    background: rgba(255,255,255,0.65) !important;
    padding: 17px !important;
}


/* BUTTONS */

div.stButton > button,
div.stFormSubmitButton > button {
    border-radius: 11px !important;
    border: 1px solid #86efac !important;
    background: #dcfce7 !important;
    color: #14532d !important;
    font-weight: 750 !important;
    min-height: 2.6rem;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #e0f2fe !important;
    border-color: #38bdf8 !important;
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
    color: #ffffff !important;
}


/* DIALOG - IMPORTANT TEXT VISIBILITY FIX */

div[role="dialog"],
div[data-testid="stDialog"] {
    background: #f0fdf4 !important;
    color: #14532d !important;
    border: 1px solid #86cfa2 !important;
    border-radius: 18px !important;
}

div[role="dialog"] > div,
div[data-testid="stDialog"] > div {
    background: #f0fdf4 !important;
    color: #14532d !important;
}

div[role="dialog"] *,
div[data-testid="stDialog"] * {
    color: #14532d !important;
}

div[role="dialog"] button[kind="primary"],
div[data-testid="stDialog"] button[kind="primary"] {
    background: #166534 !important;
    border: 1px solid #166534 !important;
    color: #ffffff !important;
}

div[role="dialog"] button[kind="primary"] *,
div[data-testid="stDialog"] button[kind="primary"] * {
    color: #ffffff !important;
}

div[role="dialog"] button:not([kind="primary"]),
div[data-testid="stDialog"] button:not([kind="primary"]) {
    background: #dcfce7 !important;
    color: #14532d !important;
    border: 1px solid #86cfa2 !important;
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


# -------------------- COMMON FUNCTIONS --------------------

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

def product_grid(products, selection=None):

    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    # Two columns: left and right product cards

    columns = st.columns(2)

    for index, product_id in enumerate(product_ids):

        item = products[product_id]

        with columns[index % 2]:

            with st.container(border=True):

                image_value = item.get("image", "❔")

                if isinstance(image_value, str) and image_value.startswith("http"):

                    st.image(
                        image_value,
                        width=145
                    )

                else:

                    st.markdown(
                        f'<div class="product-emoji">{image_value}</div>',
                        unsafe_allow_html=True
                    )

                st.markdown(
                    f'<div class="product-name">{item["name"]}</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="product-info">{money(item["price"])}</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    f'<div class="product-info">Available stock: {item["stock"]}</div>',
                    unsafe_allow_html=True
                )

                if selection == "customer":

                    if st.button(
                        "Select Product",
                        key=f"customer_select_{product_id}",
                        use_container_width=True
                    ):

                        st.session_state.selected_customer_product = product_id
                        st.session_state.page = "customer_add"
                        st.rerun()

                elif selection == "admin":

                    if st.button(
                        "Select Product",
                        key=f"admin_select_{product_id}",
                        use_container_width=True
                    ):

                        st.session_state.selected_admin_product = product_id
                        st.rerun()


# -------------------- CUSTOMER CONFIRMATION --------------------

@st.dialog("Confirm Adding to Cart")
def confirm_add_dialog(product_id, quantity):

    products = st.session_state.customer_products
    item = products[product_id]

    st.write(f"Product: **{item['name']}**")
    st.write(f"Quantity: **{quantity}**")

    st.write(
        f"Total amount: **{money(item['price'] * quantity)}**"
    )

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

@st.dialog("Confirm Product Change")
def confirm_admin_dialog(action, product_id, new_value=None):

    products = st.session_state.admin_products
    item = products[product_id]

    if action == "delete":

        st.write(f"Delete **{item['name']}**?")
        st.write("This product will be removed from the admin list.")

    elif action == "price":

        st.write(f"Update the price of **{item['name']}**?")
        st.write(f"Old price: **{money(item['price'])}**")
        st.write(f"New price: **{money(new_value)}**")

    elif action == "stock":

        st.write(f"Update the stock of **{item['name']}**?")
        st.write(f"Old stock: **{item['stock']}**")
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

    st.markdown(
        '<div class="welcome-box">',
        unsafe_allow_html=True
    )

    st.image(
        BASKET_IMAGE,
        width=360
    )

    st.markdown(
        '<div class="welcome-heading">Welcome to ShopFlow</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="welcome-description">'
        'ShopFlow is a beginner-level Python project created to practise '
        'Python fundamentals. This web application is a demonstration of '
        'my original console-based project, redesigned using Streamlit.'
        '</p>',
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

    st.subheader("Choose Your Preference")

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
            "Admin",
            use_container_width=True
        ):

            start_admin()
            st.rerun()

    with third:

        if st.button(
            "Exit",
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

    first, second, third = st.columns(3)

    with first:

        if st.button("View Products", use_container_width=True):

            st.session_state.page = "customer_view"
            st.rerun()

    with second:

        if st.button("Search Product", use_container_width=True):

            st.session_state.page = "customer_search"
            st.rerun()

    with third:

        if st.button("Add to Cart", use_container_width=True):

            st.session_state.page = "customer_add"
            st.rerun()

    if st.button("View Cart", use_container_width=True):

        st.session_state.page = "cart"
        st.rerun()

    if st.button("Back to Main Menu"):

        go_home()
        st.rerun()

    st.markdown("---")

    st.subheader("Available Products")

    product_grid(st.session_state.customer_products)


# -------------------- CUSTOMER VIEW PRODUCTS --------------------

elif st.session_state.page == "customer_view":

    show_header("Customer / View Products")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    st.subheader("Our Products")

    product_grid(st.session_state.customer_products)


# -------------------- CUSTOMER SEARCH PRODUCT --------------------

elif st.session_state.page == "customer_search":

    show_header("Customer / Search Product")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    st.subheader("Choose a Product")

    st.caption("Browse the product cards and select the item you want.")

    product_grid(
        st.session_state.customer_products,
        selection="customer"
    )


# -------------------- CUSTOMER ADD TO CART --------------------

elif st.session_state.page == "customer_add":

    show_header("Customer / Add to Cart")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.session_state.selected_customer_product = None
        st.rerun()

    st.subheader("Choose a Product")

    products = st.session_state.customer_products

    product_grid(
        products,
        selection="customer"
    )

    selected_id = st.session_state.selected_customer_product

    if selected_id is not None and selected_id in products:

        item = products[selected_id]

        st.markdown("---")

        st.subheader(f"Add {item['name']}")

        if item["stock"] <= 0:

            st.error("This product is out of stock.")

        else:

            quantity = st.number_input(
                "Choose Quantity",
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

                confirm_add_dialog(
                    selected_id,
                    int(quantity)
                )


# -------------------- CUSTOMER CART --------------------

elif st.session_state.page == "cart":

    show_header("Customer / Your Cart")

    if st.button("← Back to Customer Menu"):

        st.session_state.page = "customer"
        st.rerun()

    products = st.session_state.customer_p