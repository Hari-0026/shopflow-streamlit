
import streamlit as st
from copy import deepcopy
import re


st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="wide"
)


# -------------------- PRODUCT ILLUSTRATIONS --------------------

def cartoon_image(kind):

    pictures = {

        "basket": """
        <svg viewBox="0 0 300 220" xmlns="http://www.w3.org/2000/svg">
            <path d="M80 100 Q90 15 150 35 Q210 15 220 100"
                  fill="none" stroke="#28734b" stroke-width="12"
                  stroke-linecap="round"/>
            <path d="M48 91 L252 91 L225 195 L75 195 Z"
                  fill="#b8e6a3" stroke="#28734b" stroke-width="6"/>
            <path d="M65 120 L235 120 M72 150 L228 150 M80 178 L220 178"
                  stroke="#75b982" stroke-width="5"/>
            <circle cx="112" cy="75" r="28" fill="#f59e0b"/>
            <path d="M110 48 Q120 30 135 40" fill="none"
                  stroke="#28734b" stroke-width="5"/>
            <circle cx="158" cy="67" r="29" fill="#ef7777"/>
            <path d="M156 39 Q170 25 179 37" fill="none"
                  stroke="#28734b" stroke-width="5"/>
            <path d="M188 90 Q175 48 207 43 Q239 48 220 91 Z"
                  fill="#62b96b" stroke="#28734b" stroke-width="4"/>
            <path d="M202 49 Q208 35 221 34" fill="none"
                  stroke="#28734b" stroke-width="4"/>
            <path d="M120 93 Q115 64 139 61 Q160 66 151 95 Z"
                  fill="#f7d76b" stroke="#28734b" stroke-width="3"/>
        </svg>
        """,

        "milk": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <path d="M60 34 L75 15 L115 15 L130 34 L130 130
                     Q95 142 60 130 Z"
                  fill="#e8f7ff" stroke="#28734b" stroke-width="5"/>
            <path d="M75 15 L75 34 L60 34 M115 15 L115 34 L130 34"
                  fill="none" stroke="#28734b" stroke-width="4"/>
            <rect x="78" y="6" width="34" height="12" rx="3"
                  fill="#7dd3fc" stroke="#28734b" stroke-width="3"/>
            <path d="M68 77 Q95 61 122 77 L122 109 Q95 122 68 109 Z"
                  fill="#bde8ff"/>
            <text x="95" y="99" font-size="18" text-anchor="middle"
                  fill="#14532d" font-weight="bold">MILK</text>
        </svg>
        """,

        "egg": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <path d="M90 18 C55 18 37 77 48 111
                     C57 145 123 145 132 111
                     C143 77 125 18 90 18 Z"
                  fill="#fff5d9" stroke="#b68b46" stroke-width="5"/>
            <ellipse cx="75" cy="75" rx="5" ry="7" fill="#28734b"/>
            <ellipse cx="105" cy="75" rx="5" ry="7" fill="#28734b"/>
            <path d="M78 96 Q90 108 102 96" fill="none"
                  stroke="#d58c50" stroke-width="4" stroke-linecap="round"/>
        </svg>
        """,

        "water": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <path d="M75 18 L105 18 L105 35 L119 48
                     L119 128 Q90 139 61 128 L61 48 L75 35 Z"
                  fill="#bdeaff" stroke="#28734b" stroke-width="5"/>
            <rect x="73" y="8" width="34" height="14" rx="4"
                  fill="#60a5fa" stroke="#28734b" stroke-width="3"/>
            <path d="M65 78 Q90 67 115 78 L115 108
                     Q90 118 65 108 Z" fill="#60c5ee"/>
            <path d="M78 52 L78 69" stroke="white" stroke-width="5"
                  stroke-linecap="round"/>
        </svg>
        """,

        "drink": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <path d="M75 20 L105 20 L105 40 L120 53
                     L116 128 Q90 139 64 128 L60 53 L75 40 Z"
                  fill="#f5a7a7" stroke="#28734b" stroke-width="5"/>
            <rect x="75" y="10" width="30" height="13" rx="4"
                  fill="#28734b"/>
            <rect x="64" y="69" width="52" height="37" rx="8"
                  fill="#fff0e8"/>
            <circle cx="90" cy="87" r="12" fill="#e85d5d"/>
            <path d="M90 75 Q96 65 104 68" fill="none"
                  stroke="#28734b" stroke-width="3"/>
        </svg>
        """,

        "cookies": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <circle cx="90" cy="77" r="53" fill="#d99b5b"
                    stroke="#945d32" stroke-width="5"/>
            <circle cx="68" cy="55" r="7" fill="#754426"/>
            <circle cx="108" cy="49" r="8" fill="#754426"/>
            <circle cx="119" cy="85" r="7" fill="#754426"/>
            <circle cx="79" cy="101" r="8" fill="#754426"/>
            <circle cx="57" cy="85" r="5" fill="#754426"/>
            <circle cx="99" cy="112" r="5" fill="#754426"/>
        </svg>
        """,

        "chips": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <path d="M52 25 L128 25 L139 130 L41 130 Z"
                  fill="#f6d66b" stroke="#28734b" stroke-width="5"/>
            <path d="M52 25 L128 25 L124 43 L56 43 Z"
                  fill="#efb94b"/>
            <path d="M55 51 Q90 41 125 51 L121 108
                     Q90 118 59 108 Z" fill="#fff0b8"/>
            <path d="M64 78 Q78 59 91 77 Q104 58 118 78"
                  fill="none" stroke="#d59a35" stroke-width="7"
                  stroke-linecap="round"/>
            <text x="90" y="101" font-size="14" text-anchor="middle"
                  fill="#79521c" font-weight="bold">CHIPS</text>
        </svg>
        """,

        "question": """
        <svg viewBox="0 0 180 150" xmlns="http://www.w3.org/2000/svg">
            <circle cx="90" cy="75" r="54" fill="#dcfce7"
                    stroke="#28734b" stroke-width="5"/>
            <text x="90" y="100" font-size="75" text-anchor="middle"
                  fill="#28734b" font-weight="bold">?</text>
        </svg>
        """
    }

    return pictures.get(kind, pictures["question"])


# -------------------- DEFAULT PRODUCTS --------------------

DEFAULT_PRODUCTS = {

    1: {
        "name": "MILK",
        "price": 40.0,
        "stock": 20,
        "image": "milk"
    },

    2: {
        "name": "EGG",
        "price": 7.0,
        "stock": 70,
        "image": "egg"
    },

    3: {
        "name": "WATER BOTTLE",
        "price": 20.0,
        "stock": 50,
        "image": "water"
    },

    4: {
        "name": "SOFT DRINK",
        "price": 20.0,
        "stock": 40,
        "image": "drink"
    },

    5: {
        "name": "COOKIES",
        "price": 10.0,
        "stock": 65,
        "image": "cookies"
    },

    6: {
        "name": "CHIPS",
        "price": 10.0,
        "stock": 75,
        "image": "chips"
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

p, label, li {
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
    font-weight: 750;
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
    color: #285d40 !important;
    text-align: center;
    line-height: 1.7;
    font-size: 1rem;
    max-width: 750px;
    margin: auto;
}

.cartoon-basket {
    max-width: 310px;
    margin: auto;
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

.selection-box {
    background: #ffffff;
    border: 2px solid #86cfa2;
    border-radius: 16px;
    padding: 17px;
    margin-top: 20px;
}

.footer-note {
    text-align: center;
    color: #397b58 !important;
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
    background: rgba(255,255,255,0.75) !important;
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

if "pending_add" not in st.session_state:
    st.session_state.pending_add = False

if "pending_admin_action" not in st.session_state:
    st.session_state.pending_admin_action = None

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
    st.session_state.pending_add = False
    st.session_state.checkout_done = False


def reset_admin_session():

    st.session_state.admin_products = None
    st.session_state.selected_admin_product = None
    st.session_state.pending_admin_action = None


def go_home():

    reset_customer_session()
    reset_admin_session()

    st.session_state.page = "home"


def start_customer():

    st.session_state.customer_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.customer_cart = {}
    st.session_state.selected_customer_product = None
    st.session_state.pending_add = False
    st.session_state.checkout_done = False

    st.session_state.page = "customer"


def start_admin():

    st.session_state.admin_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.selected_admin_product = None
    st.session_state.pending_admin_action = None
    st.session_state.next_product_id = 7

    st.session_state.page = "admin"


# -------------------- PRODUCT GRID --------------------

def product_grid(products, selection=None):

    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    columns = st.columns(2)

    for index, product_id in enumerate(product_ids):

        item = products[product_id]

        with columns[index % 2]:

            with st.container(border=True):

                picture = cartoon_image(item.get("image", "question"))

                st.markdown(
                    f"""
                    <div style="
                        display:flex;
                        justify-content:center;
                        align-items:center;
                        height:145px;
                        padding:5px;
                    ">
                        <div style="width:150px; max-width:100%;">
                            {picture}
                        </div>
                    </div>
                    """,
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
                        st.session_state.pending_add = False
                        st.rerun()

                elif selection == "admin":

                    if st.button(
                        "Select Product",
                        key=f"admin_select_{product_id}",
                        use_container_width=True
                    ):

                        st.session_state.selected_admin_product = product_id
                        st.session_state.pending_admin_action = None
                        st.rerun()


# -------------------- CUSTOMER PRODUCT SELECTION --------------------

def customer_product_selection():

    products = st.session_state.customer_products

    selected_id = st.session_state.selected_customer_product

    if selected_id is None or selected_id not in products:
        return

    item = products[selected_id]

    st.markdown("---")
    st.markdown('<div class="selection-box">', unsafe_allow_html=True)

    st.subheader(f"Selected Product: {item['name']}")

    st.write(f"Unit Price: **{money(item['price'])}**")
    st.write(f"Available Stock: **{item['stock']}**")

    if item["stock"] <= 0:

        st.error("This product is currently out of stock.")

    else:

        quantity = st.number_input(
            "Choose Quantity",
            min_value=1,
            max_value=int(item["stock"]),
            value=1,
            step=1,
            key=f"customer_quantity_{selected_id}"
        )

        total = item["price"] * quantity

        st.markdown(
            f"### Total Amount: {money(total)}"
        )

        if not st.session_state.pending_add:

            if st.button(
                "Add to Cart",
                type="primary",
                use_container_width=True
            ):

                st.session_state.pending_add = True
                st.rerun()

        else:

            st.warning(
                f"Please confirm: Add {quantity} "
                f"{item['name']} for {money(total)}?"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "Cancel",
                    use_container_width=True,
                    key="cancel_customer_add"
                ):

                    st.session_state.pending_add = False
                    st.rerun()

            with right:

                if st.button(
                    "Confirm Add",
                    type="primary",
                    use_container_width=True,
                    key="confirm_customer_add"
                ):

                    if quantity <= item["stock"]:

                        st.session_state.customer_cart[selected_id] = (
                            st.session_state.customer_cart.get(selected_id, 0)
                            + quantity
                        )

                        item["stock"] -= quantity

                        st.session_state.add_message = (
                            f"{quantity} {item['name']} added to your cart."
                        )

                        st.session_state.selected_customer_product = None
                        st.session_state.pending_add = False

                        st.session_state.page = "customer"

                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# -------------------- ADMIN CONFIRMATION --------------------

def admin_confirmation():

    pending = st.session_state.pending_admin_action

    if not pending:
        return

    product_id = pending["product_id"]
    action = pending["action"]
    new_value = pending.get("value")

    products = st.session_state.admin_products

    if product_id not in products:
        st.session_state.pending_admin_action = None
        return

    item = products[product_id]

    st.markdown("---")
    st.subheader("Confirm Your Changes")

    if action == "delete":

        st.warning(
            f"Are you sure you want to delete {item['name']}?"
        )

    elif action == "price":

        st.write(f"Product: **{item['name']}**")
        st.write(f"Previous Price: **{money(item['price'])}**")
        st.write(f"Updated Price: **{money(new_value)}**")

    elif action == "stock":

        st.write(f"Product: **{item['name']}**")
        st.write(f"Previous Stock: **{item['stock']}**")
        st.write(f"Updated Stock: **{new_value}**")

    left, right = st.columns(2)

    with left:

        if st.button(
            "Cancel",
            use_container_width=True,
            key="cancel_admin_change"
        ):

            st.session_state.pending_admin_action = None
            st.rerun()

    with right:

        if st.button(
            "Confirm",
            type="primary",
            use_container_width=True,
            key="confirm_admin_change"
        ):

            if action == "delete":

                del products[product_id]

        