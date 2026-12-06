import streamlit as st
from copy import deepcopy
from html import escape
import re

st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="wide"
)


# -------------------- DEFAULT PRODUCTS --------------------

PRODUCT_ART = {
    "MILK": """<svg viewBox="0 0 80 80" aria-label="Milk bottle">
        <path d="M30 8h20v10l7 8v43H23V26l7-8z"
        fill="#f8fafc" stroke="#38a3d5" stroke-width="3"/>
        <path d="M30 8h20v10H30z" fill="#7dd3fc"/>
        <path d="M25 39h30v17H25z" fill="#bae6fd"/>
        <path d="M30 46h20" stroke="#0284c7" stroke-width="3"
        stroke-linecap="round"/>
        <path d="M34 3h12v6H34z" fill="#0284c7"/>
    </svg>""",

    "EGG": "🥚",

    "WATER BOTTLE": "💧",

    "SOFT DRINK": """<svg viewBox="0 0 80 80" aria-label="Cola bottle">
        <path d="M33 5h14v10l-4 7v7c0 4 10 8 10 17v24
        c0 5-4 7-13 7s-13-2-13-7V46c0-9 10-13 10-17v-7l-4-7z"
        fill="#292524" stroke="#111827" stroke-width="2.5"/>
        <path d="M27 39h26v19H27z" fill="#dc2626"/>
        <path d="M31 47h18" stroke="#fff" stroke-width="3"
        stroke-linecap="round"/>
        <text x="40" y="55" font-size="7" fill="#fff"
        text-anchor="middle" font-weight="bold">COLA</text>
        <path d="M33 5h14v5H33z" fill="#dc2626"/>
    </svg>""",

    "COOKIES": "🍪",

    "CHIPS": """<svg viewBox="0 0 80 80" aria-label="Packet of potato chips">
        <path d="M19 12l42 0 5 56-52 0z"
        fill="#facc15" stroke="#d97706" stroke-width="3"/>
        <path d="M19 12l42 0-2 10H20z" fill="#ef4444"/>
        <path d="M14 68l52 0-5 6H19z" fill="#ef4444"/>
        <path d="M27 36q13-12 26 0l-3 16H30z" fill="#f59e0b"/>
        <text x="40" y="31" font-size="9" fill="#991b1b"
        text-anchor="middle" font-weight="bold">CHIPS</text>
        <path d="M32 44q8-8 16 0" fill="none"
        stroke="#fff7ed" stroke-width="3" stroke-linecap="round"/>
    </svg>"""
}


DEFAULT_PRODUCTS = {
    1: {"name": "MILK", "price": 40.0, "stock": 20},
    2: {"name": "EGG", "price": 7.0, "stock": 70},
    3: {"name": "WATER BOTTLE", "price": 20.0, "stock": 50},
    4: {"name": "SOFT DRINK", "price": 20.0, "stock": 40},
    5: {"name": "COOKIES", "price": 10.0, "stock": 65},
    6: {"name": "CHIPS", "price": 10.0, "stock": 75}
}


# -------------------- PAGE DESIGN --------------------

st.markdown("""
<style>

    .stApp {
        background: linear-gradient(135deg, #f0fdf4 0%, #effaff 100%);
        color: #173b2b;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    h1, h2, h3, h4, p, label, .stMarkdown,
    [data-testid="stCaptionContainer"] {
        color: #173b2b;
    }

    .shop-title {
        color: #14532d;
        font-size: 2.45rem;
        font-weight: 850;
        letter-spacing: -1px;
        line-height: 1.12;
        margin: 0;
    }

    .deployed-line {
        color: #28734b;
        font-size: 1rem;
        font-weight: 650;
        margin-top: 5px;
        margin-bottom: 7px;
    }

    .shop-tagline {
        color: #39835c !important;
        font-size: 0.98rem;
        margin-top: 4px;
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
        padding: 24px 20px;
        margin: 12px 0 20px 0;
    }

    .basket-art {
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
        margin: 0 auto 12px auto;
    }

    .basket-art svg {
        width: min(100%, 390px);
        height: auto;
    }

    .welcome-heading {
        color: #14532d;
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
        min-height: 155px;
        box-shadow: 0 3px 12px rgba(20, 83, 45, 0.07);
        margin-bottom: 8px;
    }

    .product-picture {
        font-size: 2.75rem;
        line-height: 1.35;
        min-height: 68px;
        display: flex;
        justify-content: center;
        align-items: center;
    }

    .product-picture svg {
        width: 68px;
        height: 68px;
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


    /* FORM LABELS AND INPUT VISIBILITY */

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
        background: rgba(255,255,255,0.45) !important;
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
    div.stFormSubmitButton > button[kind="primary"],
    button[data-testid="stBaseButton-primary"] {
        background: #166534 !important;
        border-color: #166534 !important;
        color: #ffffff !important;
    }

    div.stButton > button[kind="primary"]:hover,
    div.stFormSubmitButton > button[kind="primary"]:hover,
    button[data-testid="stBaseButton-primary"]:hover {
        background: #15803d !important;
        border-color: #15803d !important;
        color: #ffffff !important;
    }

    [data-testid="stAlert"] p {
        color: inherit !important;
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
        f'<div class="shop-tagline">{escape(subtitle)}</div>',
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

def product_grid(products, mode="view"):

    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    # Three cards per row.
    columns = st.columns(3)

    for index, product_id in enumerate(product_ids):

        item = products[product_id]

        product_name = item["name"]
        picture = PRODUCT_ART.get(product_name, "❔")

        with columns[index % 3]:

            st.markdown(f"""
                <div class="product-card">

                    <div class="product-picture">
                        {picture}
                    </div>

                    <div class="product-name">
                        {escape(product_name)}
                    </div>

                    <div class="product-info">
                        {money(item['price'])}
                    </div>

                    <div class="product-info">
                        Available stock: {item['stock']}
                    </div>

                </div>
            """, unsafe_allow_html=True)

            if mode == "customer_select":

                if st.button(
                    "Select Product",
                    key=f"customer_select_{product_id}",
                    use_container_width=True
                ):

                    st.session_state.selected_customer_product = product_id
                    st.session_state.page = "customer_add"
                    st.rerun()

            elif mode == "admin_select":

                if st.button(
                    "Select Product",
                    key=f"admin_select_{product_id}",
                    use_container_width=True
                ):

                    st.session_state.selected_admin_product = product_id
                    st.rerun()


# -------------------- CUSTOMER CONFIRMATION --------------------

@st.dialog("Confirm adding to cart")
def confirm_add_dialog(product_id, quantity):

    item = st.session_state.customer_products[product_id]

    st.write(f"**Product:** {item['name']}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Total amount:** {money(item['price'] * quantity)}")

    st.write("Do you want to add this product to your cart?")

    cancel_col, confirm_col = st.columns(2)

    with cancel_col:

        if st.button("Cancel", use_container_width=True):

            st.session_state.selected_customer_product = None
            st.rerun()

    with confirm_col:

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

                st.session_state.add_message = (
                    f"{quantity} {item['name']} added to your cart."
                )

                st.session_state.selected_customer_product = None
                st.session_state.page = "customer"

            st.rerun()


# -------------------- ADMIN CONFIRMATION --------------------

@st.dialog("Confirm product change")
def confirm_admin_dialog(action, product_id, new_value=None):

    products = st.session_state.admin_products
    item = products[product_id]

    if action == "delete":

        st.write(
            f"Are you sure you want to delete **{item['name']}**?"
        )

        st.warning(
            "This product will be removed from this admin session."
        )

    elif action == "price":

        st.write(f"Update the price of **{item['name']}**?")

        st.write(
            f"Previous price: **{money(item['price'])}**"
        )

        st.write(
            f"New price: **{money(new_value)}**"
        )

    elif action == "stock":

        st.write(f"Update the stock of **{item['name']}**?")

        st.write(
            f"Previous stock: **{item['stock']}**"
        )

        st.write(
            f"New stock: **{new_value}**"
        )

    cancel_col, confirm_col = st.columns(2)

    with cancel_col:

        if st.button("Cancel", use_container_width=True):
            st.rerun()

    with confirm_col:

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

    st.markdown("""
    <div class="welcome-box">

      <div class="basket-art">

        <svg viewBox="0 0 420 220"
        xmlns="http://www.w3.org/2000/svg"
        role="img" aria-label="A basket filled with groceries">

          <ellipse cx="210" cy="194" rx="145" ry="13"
          fill="#b7dfc5" opacity=".55"/>

          <path d="M122 91 Q126 25 210 25 Q294 25 298 91"
          fill="none" stroke="#a16207"
          stroke-width="13" stroke-linecap="round"/>

          <path d="M111 92 L309 92 L282 184 Q210 202 138 184 Z"
          fill="#c58a45" stroke="#8b5a2b" stroke-width="6"/>

          <path d="M132 113 L289 113 M139 137 L281 137
          M146 160 L274 160"
          stroke="#e9bd78" stroke-width="8"
          stroke-linecap="round"/>

          <path d="M158 90 Q148 48 178 43 Q202 48 194 94"
          fill="#ef4444" stroke="#b91c1c" stroke-width="3"/>

          <path d="M173 47 Q169 32 184 30"
          fill="none" stroke="#15803d"
          stroke-width="7" stroke-linecap="round"/>

          <path d="M198 91 Q185 48 219 39 Q249 46 235 96"
          fill="#facc15" stroke="#ca8a04" stroke-width="3"/>

          <path d="M213 42 Q208 27 224 24"
          fill="none" stroke="#15803d"
          stroke-width="7" stroke-linecap="round"/>

          <path d="M235 94 Q236 52 270 57 Q294 75 271 103"
          fill="#22c55e" stroke="#15803d" stroke-width="3"/>

          <path d="M252 68 Q260 49 275 50"
          fill="none" stroke="#166534"
          stroke-width="6" stroke-linecap="round"/>

          <rect x="91" y="54" width="36" height="76" rx="8"
          fill="#f8fafc" stroke="#0ea5e9"
          stroke-width="4" transform="rotate(-9 91 54)"/>

          <rect x="96" y="68" width="28" height="23" rx="4"
          fill="#7dd3fc" transform="rotate(-9 96 68)"/>

          <path d="M95 54 L121 50 L119 42 L97 46 Z"
          fill="#0284c7"/>

          <path d="M290 75 L326 82 L315 133 L279 125 Z"
          fill="#dc2626" stroke="#991b1b" stroke-width="4"/>

          <path d="M288 88 L320 94"
          stroke="#fca5a5" stroke-width="5"/>

          <text x="302" y="113" font-size="12"
          font-weight="bold" fill="white"
          text-anchor="middle">COLA</text>

          <path d="M108 92 L312 92"
          stroke="#8b5a2b" stroke-width="8"
          stroke-linecap="round"/>

        </svg>

      </div>

      <div class="welcome-heading">
        Welcome to ShopFlow
      </div>

      <p class="welcome-description">

        ShopFlow is a beginner-level Python project created to practise
        Python fundamentals. This web application is a demonstration of
        my original console-based project, redesigned using Streamlit.

      </p>

    </div>
    """, unsafe_allow_html=True)

    st.subheader("Choose your preference")

    first, second, third = st.columns(3)

    with first:

        if st.button(
            "🛒  Customer",
            type="primary",
            use_container_width=True
        ):

            start_customer()
            st.rerun()

    with second:

        if st.button(
            "🧑‍💼  Admin",
            use_container_width=True
        ):

            start_admin()
            st.rerun()

    with third:

        if st.button(
            "🚪  Exit",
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
       