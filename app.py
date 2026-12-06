import re
from copy import deepcopy
from html import escape

import streamlit as st

st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="centered",
)


# ==================== CARTOON PICTURES (SVG) ====================
# Every picture is drawn with simple shapes. No photos, no real brands.

PRODUCT_ART = {
    "milk": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Milk carton">
<path d="M24 28 L40 12 L56 28 Z" fill="#7dd3fc" stroke="#0369a1" stroke-width="3" stroke-linejoin="round"/>
<rect x="24" y="28" width="32" height="42" rx="3" fill="#ffffff" stroke="#0369a1" stroke-width="3"/>
<rect x="25.5" y="39" width="29" height="14" fill="#bae6fd"/>
<text x="40" y="50" font-size="10" font-weight="bold" fill="#075985" text-anchor="middle">MILK</text>
<circle cx="34" cy="61" r="1.8" fill="#0369a1"/>
<circle cx="46" cy="61" r="1.8" fill="#0369a1"/>
<path d="M36 64 Q40 68 44 64" fill="none" stroke="#0369a1" stroke-width="2" stroke-linecap="round"/>
</svg>
""",
    "egg": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Egg">
<path d="M40 8 C56 8 64 38 64 52 C64 64 54 72 40 72 C26 72 16 64 16 52 C16 38 24 8 40 8 Z" fill="#fff7ed" stroke="#b45309" stroke-width="3"/>
<ellipse cx="29" cy="27" rx="4" ry="8" fill="#ffffff" transform="rotate(15 29 27)"/>
<circle cx="32" cy="48" r="2.6" fill="#44403c"/>
<circle cx="48" cy="48" r="2.6" fill="#44403c"/>
<path d="M34 57 Q40 63 46 57" fill="none" stroke="#44403c" stroke-width="2.5" stroke-linecap="round"/>
</svg>
""",
    "water": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Water bottle">
<rect x="34" y="5" width="12" height="9" rx="2" fill="#0284c7" stroke="#075985" stroke-width="2.5"/>
<path d="M33 14 H47 V20 Q58 26 58 36 V68 Q58 74 52 74 H28 Q22 74 22 68 V36 Q22 26 33 20 Z" fill="#e0f2fe" stroke="#0369a1" stroke-width="3" stroke-linejoin="round"/>
<path d="M24.5 47 Q32 42 40 47 T55.5 47 V67 Q55.5 71.5 52 71.5 H28 Q24.5 71.5 24.5 67 Z" fill="#7dd3fc"/>
<circle cx="33" cy="58" r="2.3" fill="#ffffff"/>
<circle cx="44" cy="63" r="2.8" fill="#ffffff"/>
<circle cx="46" cy="54" r="1.8" fill="#ffffff"/>
</svg>
""",
    "soda": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Soft drink can">
<path d="M47 12 L52 3 H60" fill="none" stroke="#ef4444" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="28" y="9" width="24" height="8" rx="3" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>
<rect x="24" y="15" width="32" height="56" rx="7" fill="#f97316" stroke="#9a3412" stroke-width="3"/>
<rect x="25.5" y="31" width="29" height="22" fill="#fef3c7"/>
<text x="40" y="46" font-size="10" font-weight="bold" fill="#9a3412" text-anchor="middle">SODA</text>
<circle cx="34" cy="61" r="1.8" fill="#7c2d12"/>
<circle cx="46" cy="61" r="1.8" fill="#7c2d12"/>
<path d="M36 64 Q40 68 44 64" fill="none" stroke="#7c2d12" stroke-width="2" stroke-linecap="round"/>
</svg>
""",
    "cookies": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cookie">
<circle cx="40" cy="40" r="29" fill="#d9a066" stroke="#7c4a1d" stroke-width="3"/>
<circle cx="29" cy="28" r="4.5" fill="#5b3a1e"/>
<circle cx="50" cy="26" r="4" fill="#5b3a1e"/>
<circle cx="57" cy="44" r="4.5" fill="#5b3a1e"/>
<circle cx="24" cy="46" r="4" fill="#5b3a1e"/>
<circle cx="45" cy="57" r="4.5" fill="#5b3a1e"/>
<circle cx="37" cy="40" r="3.5" fill="#5b3a1e"/>
</svg>
""",
    "chips": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Packet of chips">
<path d="M20 10 H60 L64 70 H16 Z" fill="#facc15" stroke="#b45309" stroke-width="3" stroke-linejoin="round"/>
<path d="M20 10 H60 L61 19 H19 Z" fill="#ef4444"/>
<path d="M17 62 H63 L64 70 H16 Z" fill="#ef4444"/>
<text x="40" y="35" font-size="10" font-weight="bold" fill="#991b1b" text-anchor="middle">CHIPS</text>
<ellipse cx="40" cy="48" rx="14" ry="9" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>
<path d="M33 48 Q40 42 47 48" fill="none" stroke="#fff7ed" stroke-width="2.5" stroke-linecap="round"/>
</svg>
""",
    "unknown": """
<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="New product">
<circle cx="40" cy="40" r="29" fill="#e0f2fe" stroke="#0369a1" stroke-width="3"/>
<text x="40" y="55" font-size="42" font-weight="bold" fill="#0369a1" text-anchor="middle">?</text>
</svg>
""",
}

BASKET_ART = """
<svg viewBox="0 0 420 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A basket full of groceries">
<ellipse cx="210" cy="206" rx="150" ry="13" fill="#b7dfc5" opacity="0.6"/>
<path d="M120 100 Q124 22 210 22 Q296 22 300 100" fill="none" stroke="#a16207" stroke-width="13" stroke-linecap="round"/>
<rect x="92" y="52" width="38" height="78" rx="8" fill="#ffffff" stroke="#0369a1" stroke-width="4" transform="rotate(-10 111 91)"/>
<rect x="96" y="70" width="30" height="24" rx="4" fill="#7dd3fc" transform="rotate(-10 111 91)"/>
<circle cx="170" cy="78" r="34" fill="#ef4444" stroke="#b91c1c" stroke-width="4"/>
<path d="M170 46 Q168 30 182 27" fill="none" stroke="#15803d" stroke-width="7" stroke-linecap="round"/>
<ellipse cx="158" cy="66" rx="7" ry="11" fill="#fca5a5" transform="rotate(25 158 66)"/>
<path d="M200 98 Q190 54 224 44 Q254 52 240 102 Z" fill="#facc15" stroke="#ca8a04" stroke-width="4"/>
<path d="M218 47 Q213 31 229 28" fill="none" stroke="#15803d" stroke-width="7" stroke-linecap="round"/>
<circle cx="268" cy="82" r="30" fill="#22c55e" stroke="#15803d" stroke-width="4"/>
<path d="M268 54 Q276 40 290 42" fill="none" stroke="#166534" stroke-width="6" stroke-linecap="round"/>
<rect x="290" y="62" width="36" height="66" rx="9" fill="#f97316" stroke="#9a3412" stroke-width="4" transform="rotate(10 308 95)"/>
<text x="308" y="102" font-size="11" font-weight="bold" fill="#ffffff" text-anchor="middle" transform="rotate(10 308 95)">SODA</text>
<path d="M104 98 L316 98 L288 190 Q210 210 132 190 Z" fill="#c58a45" stroke="#8b5a2b" stroke-width="6" stroke-linejoin="round"/>
<path d="M130 120 H290 M137 144 H283 M144 168 H276" stroke="#e9bd78" stroke-width="8" stroke-linecap="round"/>
<path d="M100 98 H320" stroke="#8b5a2b" stroke-width="9" stroke-linecap="round"/>
</svg>
"""


# ==================== DEFAULT PRODUCTS ====================
# Fresh copies of this are made for every customer / admin session.

DEFAULT_PRODUCTS = {
    1: {"name": "MILK", "price": 40.0, "stock": 20, "art": "milk"},
    2: {"name": "EGG", "price": 7.0, "stock": 70, "art": "egg"},
    3: {"name": "WATER BOTTLE", "price": 20.0, "stock": 50, "art": "water"},
    4: {"name": "SOFT DRINK", "price": 20.0, "stock": 40, "art": "soda"},
    5: {"name": "COOKIES", "price": 10.0, "stock": 65, "art": "cookies"},
    6: {"name": "CHIPS", "price": 10.0, "stock": 75, "art": "chips"},
}


# ==================== PAGE STYLE ====================

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #f0fdf4 0%, #effaff 100%); color: #173b2b; }
.block-container { padding-top: 4rem; padding-bottom: 3rem; max-width: 720px; }
h1, h2, h3, h4, p, label, li, .stMarkdown, [data-testid="stCaptionContainer"] { color: #173b2b; }
.shop-title { color: #14532d; font-size: 2.3rem; font-weight: 850; letter-spacing: -1px; line-height: 1.15; margin: 0; }
.deployed-line { color: #28734b; font-size: 1rem; font-weight: 650; margin-top: 5px; margin-bottom: 7px; }
.shop-tagline { color: #2f7a53 !important; font-size: 0.98rem; margin-top: 4px; }
.section-line { border: 0; border-top: 2px solid #a7e7bd; margin: 12px 0 22px 0; }
.welcome-box { background: linear-gradient(120deg, #dcfce7, #e0f2fe); border: 1px solid #bbf7d0; border-radius: 22px; padding: 24px 20px; margin: 12px 0 20px 0; }
.basket-art { display: flex; justify-content: center; width: 100%; margin: 0 auto 12px auto; }
.basket-art svg { width: min(100%, 380px); height: auto; }
.welcome-heading { color: #14532d; text-align: center; font-size: 1.65rem; font-weight: 800; margin: 4px 0 8px 0; }
.welcome-description { color: #264d39 !important; text-align: center; font-size: 1rem; line-height: 1.6; margin: 0 auto; max-width: 760px; }
.product-card { background: #ffffff; border: 2px solid #c8efd6; border-radius: 17px; padding: 12px 6px 11px 6px; text-align: center; box-shadow: 0 3px 12px rgba(20, 83, 45, 0.07); margin-bottom: 8px; }
.product-card.selected { border: 3px solid #16a34a; background: #f0fdf4; }
.product-picture { display: flex; justify-content: center; align-items: center; min-height: 80px; }
.product-picture svg { width: 72px; height: 72px; }
.product-name { color: #14532d !important; font-weight: 800; font-size: 1rem; margin-top: 4px; }
.product-info { color: #2f5d46 !important; font-size: 0.92rem; margin-top: 4px; }
.footer-note { text-align: center; color: #3f6b55 !important; font-size: 0.9rem; padding-top: 22px; }
.qty-box { height: 3rem; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: 800; color: #14532d; background: #ffffff; border: 2px solid #86cfa2; border-radius: 11px; }
[data-testid="stWidgetLabel"] p, .stTextInput label, .stNumberInput label { color: #14532d !important; font-weight: 700 !important; opacity: 1 !important; }
div[data-baseweb="input"], div[data-baseweb="textarea"] { background-color: #ffffff !important; border: 1px solid #86cfa2 !important; border-radius: 10px !important; }
div[data-baseweb="input"] input, .stTextInput input, .stNumberInput input { background-color: #ffffff !important; color: #173b2b !important; -webkit-text-fill-color: #173b2b !important; caret-color: #14532d !important; }
input::placeholder { color: #5f7467 !important; -webkit-text-fill-color: #5f7467 !important; opacity: 1 !important; }
[data-testid="stForm"] { border: 1px solid #b7dfc5 !important; border-radius: 16px !important; background: rgba(255,255,255,0.55) !important; padding: 16px !important; }

/* ALL BUTTONS: same width (full), same height, same look */
div.stButton, [data-testid="stButton"], div.stFormSubmitButton, [data-testid="stFormSubmitButton"], [data-testid="stElementContainer"]:has(.stButton), [data-testid="stElementContainer"]:has([data-testid="stButton"]), [data-testid="stElementContainer"]:has(.stFormSubmitButton), [data-testid="stElementContainer"]:has([data-testid="stFormSubmitButton"]), .element-container:has(.stButton), .element-container:has(.stFormSubmitButton) { width: 100% !important; max-width: 100% !important; }
div.stButton > button, div.stFormSubmitButton > button, [data-testid="stButton"] button, [data-testid="stFormSubmitButton"] button { width: 100% !important; min-height: 3rem !important; height: 3rem !important; padding: 0 0.4rem !important; border-radius: 11px !important; border: 1px solid #4ade80 !important; background: #dcfce7 !important; color: #14532d !important; font-weight: 700 !important; font-size: 1rem !important; line-height: 1.1 !important; }
div.stButton > button p, div.stFormSubmitButton > button p, [data-testid="stButton"] button p { margin: 0 !important; font-size: 1rem !important; color: inherit !important; }
div.stButton > button:hover, div.stFormSubmitButton > button:hover { border-color: #0284c7 !important; background: #e0f2fe !important; color: #075985 !important; }
div.stButton > button[kind="primary"], div.stFormSubmitButton > button[kind="primary"], button[data-testid="stBaseButton-primary"], button[data-testid="stBaseButton-primaryFormSubmit"] { background: #166534 !important; border-color: #166534 !important; color: #ffffff !important; }
div.stButton > button[kind="primary"]:hover, div.stFormSubmitButton > button[kind="primary"]:hover, button[data-testid="stBaseButton-primary"]:hover { background: #15803d !important; border-color: #15803d !important; color: #ffffff !important; }
div.stButton > button:disabled { background: #e5e7eb !important; color: #4b5563 !important; border-color: #d1d5db !important; }
/* Make success message text white */
[data-testid="stAlert"] p {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Keep columns side by side, even on a phone */
[data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: 0.6rem !important; }
[data-testid="stColumn"], [data-testid="column"] { min-width: 0 !important; flex: 1 1 0 !important; width: auto !important; }

/* The panel that opens right under the selected product */
@keyframes slideDown { from { opacity: 0; transform: translateY(-12px); } to { opacity: 1; transform: translateY(0); } }
[data-testid="stVerticalBlockBorderWrapper"]:has(.slide-panel) { border: 2px solid #4ade80 !important; background: #f7fff9 !important; border-radius: 16px !important; animation: slideDown 0.25s ease-out; }
</style>
""", unsafe_allow_html=True)


# ==================== SESSION DATA ====================

STARTING_VALUES = {
    "page": "home",
    "customer_products": None,      # temporary copy for the customer
    "customer_cart": {},            # {product_id: quantity}
    "admin_products": None,         # separate temporary copy for the admin
    "next_product_id": 7,
    "selected_customer": None,
    "selected_admin": None,
    "pending_add": None,            # waiting for "Confirm" on add to cart
    "pending_admin": None,          # waiting for "Confirm" on an admin change
    "message": None,                # (kind, text) shown once
    "checkout_done": False,
    "order": None,
    "add_form_count": 0,
    "draft_qty": 1,                 # quantity shown in the - / + box
    "draft_stock": 0,               # stock shown in the - / + box
}

for key, value in STARTING_VALUES.items():
    if key not in st.session_state:
        st.session_state[key] = deepcopy(value)

CUSTOMER_PAGES = ["customer", "customer_view", "customer_search",
                  "customer_add", "cart", "checkout"]
ADMIN_PAGES = ["admin", "admin_view", "admin_add", "admin_delete",
               "admin_price", "admin_stock"]

# Safety: if a page needs data that does not exist, go back to home.
if st.session_state.page in CUSTOMER_PAGES and st.session_state.customer_products is None:
    st.session_state.page = "home"
if st.session_state.page in ADMIN_PAGES and st.session_state.admin_products is None:
    st.session_state.page = "home"


# ==================== BUTTONS (all the same width) ====================

def button(label, **kwargs):
    # Every button stretches to the full width of its column / card.
    # New Streamlit uses width="stretch"; older versions use use_container_width.
    try:
        return st.button(label, width="stretch", **kwargs)
    except TypeError:
        return st.button(label, use_container_width=True, **kwargs)


def submit_button(label, **kwargs):
    try:
        return st.form_submit_button(label, width="stretch", **kwargs)
    except TypeError:
        return st.form_submit_button(label, use_container_width=True, **kwargs)


# ==================== SMALL HELPERS ====================

def money(value):
    return f"₹{value:,.2f}"


def show_html(text):
    # Remove blank lines and indentation so Streamlit's Markdown
    # does not break the HTML.
    one_line = " ".join(line.strip() for line in text.splitlines() if line.strip())
    st.markdown(one_line, unsafe_allow_html=True)


def show_header(subtitle, title="ShopFlow"):
    show_html(f'<div class="shop-title">{escape(title)}</div>')
    show_html('<div class="deployed-line">— Deployed by Hari</div>')
    show_html(f'<div class="shop-tagline">{escape(subtitle)}</div>')
    show_html('<hr class="section-line">')


def set_message(kind, text):
    st.session_state.message = (kind, text)


def show_message():
    # Shows the saved message one time, then removes it.
    if st.session_state.message is not None:
        kind, text = st.session_state.message
        st.session_state.message = None
        if kind == "success":
            st.success(text)
        else:
            st.error(text)


def go_to(page):
    # Move to another page and clear anything half-finished.
    st.session_state.page = page
    st.session_state.selected_customer = None
    st.session_state.selected_admin = None
    st.session_state.pending_add = None
    st.session_state.pending_admin = None
    st.session_state.message = None
    st.session_state.checkout_done = False
    st.rerun()


def start_customer():
    st.session_state.customer_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.customer_cart = {}
    go_to("customer")


def start_admin():
    st.session_state.admin_products = deepcopy(DEFAULT_PRODUCTS)
    st.session_state.next_product_id = 7
    go_to("admin")


def go_home():
    # Ends BOTH sessions: all temporary changes are thrown away.
    st.session_state.customer_products = None
    st.session_state.customer_cart = {}
    st.session_state.admin_products = None
    st.session_state.order = None
    go_to("home")


def cart_count():
    return sum(st.session_state.customer_cart.values())


def stepper(draft_key, low, high, name):
    # A  [ - ]  number  [ + ]  row. The number lives in session state
    # under draft_key. high=None means there is no upper limit.
    value = st.session_state[draft_key]

    minus_col, number_col, plus_col = st.columns(3)

    with minus_col:
        if button("−", key=f"{name}_minus", disabled=value <= low):
            st.session_state[draft_key] = value - 1
            st.rerun()

    with number_col:
        show_html(f'<div class="qty-box">{value}</div>')

    with plus_col:
        at_top = high is not None and value >= high
        if button("+", key=f"{name}_plus", disabled=at_top):
            st.session_state[draft_key] = value + 1
            st.rerun()

    return value


# ==================== PRODUCT GRID (2 COLUMNS) ====================

def show_product_grid(products, select_key=None, prefix="grid", panel=None):
    # select_key=None  -> display only (no buttons)
    # select_key="..." -> each card gets a Select button.
    # panel            -> a function that draws the controls. It is
    #                     drawn RIGHT BELOW the row of the chosen product.
    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    chosen = st.session_state[select_key] if select_key else None

    for start in range(0, len(product_ids), 2):
        row_ids = product_ids[start:start + 2]
        row = st.columns(2)

        for offset, product_id in enumerate(row_ids):
            item = products[product_id]

            with row[offset]:
                card_class = "product-card selected" if product_id == chosen else "product-card"
                picture = PRODUCT_ART.get(item["art"], PRODUCT_ART["unknown"])

                if item["stock"] <= 0:
                    stock_text = "Out of stock"
                else:
                    stock_text = f"Stock: {item['stock']}"

                show_html(f"""
                    <div class="{card_class}">
                    <div class="product-picture">{picture}</div>
                    <div class="product-name">{escape(item['name'])}</div>
                    <div class="product-info">{money(item['price'])}</div>
                    <div class="product-info">{stock_text}</div>
                    </div>
                """)

                if select_key:
                    label = "✔ Selected" if product_id == chosen else "Select"
                    if button(label, key=f"{prefix}_{product_id}"):
                        st.session_state[select_key] = product_id
                        st.session_state.pending_add = None
                        st.session_state.pending_admin = None
                        st.session_state.draft_qty = 1
                        st.session_state.draft_stock = item["stock"]
                        st.rerun()

        # The panel opens directly under the row that holds the chosen product.
        if panel is not None and chosen in row_ids:
            panel(chosen)


# ==================== CUSTOMER PANELS ====================

def search_panel(product_id):
    item = st.session_state.customer_products[product_id]

    with st.container(border=True):
        show_html('<span class="slide-panel"></span>')
        st.subheader(item["name"])
        st.write(f"Price: **{money(item['price'])}**")
        st.write(f"Available stock: **{item['stock']}**")

        if item["stock"] <= 0:
            st.error("This product is currently out of stock.")
        elif button("Go to Add to Cart", type="primary", key="search_to_add"):
            # Keep the chosen product and open the Add to Cart page.
            st.session_state.page = "customer_add"
            st.session_state.pending_add = None
            st.session_state.draft_qty = 1
            st.rerun()


def add_panel(product_id):
    item = st.session_state.customer_products[product_id]
    cart = st.session_state.customer_cart

    with st.container(border=True):
        show_html('<span class="slide-panel"></span>')
        st.subheader(f"Add {item['name']} to cart")
        show_message()

        if item["stock"] <= 0:
            st.error("This product is currently out of stock.")
            return

        pending = st.session_state.pending_add

        if pending is None:
            # Step 1: choose the quantity with - and +
            st.session_state.draft_qty = max(1, min(st.session_state.draft_qty, item["stock"]))

            st.write(f"Price: **{money(item['price'])}**  |  Available: **{item['stock']}**")
            quantity = stepper("draft_qty", 1, item["stock"], "qty")
            st.write(f"Total: **{money(item['price'] * quantity)}**")

            if button("Add to Cart", type="primary", key="add_continue"):
                st.session_state.pending_add = {"qty": quantity}
                st.rerun()

        else:
            # Step 2: confirm
            st.markdown("**Please confirm**")
            st.write(f"Product: **{item['name']}**")
            st.write(f"Quantity: **{pending['qty']}**")
            st.write(f"Total: **{money(item['price'] * pending['qty'])}**")

            cancel_col, confirm_col = st.columns(2)

            with cancel_col:
                if button("Cancel", key="add_cancel"):
                    st.session_state.pending_add = None
                    st.rerun()

            with confirm_col:
                if button("Confirm", type="primary", key="add_confirm"):
                    qty = pending["qty"]

                    if qty > item["stock"]:
                        set_message("error", "Not enough stock available. Please choose a smaller quantity.")
                    else:
                        cart[product_id] = cart.get(product_id, 0) + qty
                        item["stock"] -= qty
                        set_message("success", f"{qty} x {item['name']} added to your cart. "
                                               f"Items in cart: {cart_count()}")

                    st.session_state.pending_add = None
                    st.session_state.draft_qty = 1
                    st.rerun()


# ==================== ADMIN PANELS ====================

def admin_confirm_block(product_id):
    pending = st.session_state.pending_admin
    products = st.session_state.admin_products
    item = products[product_id]
    action = pending["action"]

    st.markdown("**Please confirm**")

    if action == "delete":
        st.write(f"Delete **{item['name']}** from the product list?")
    elif action == "price":
        st.write(f"Product: **{item['name']}**")
        st.write(f"Previous price: **{money(item['price'])}**")
        st.write(f"New price: **{money(pending['value'])}**")
    elif action == "stock":
        st.write(f"Product: **{item['name']}**")
        st.write(f"Previous stock: **{item['stock']}**")
        st.write(f"New stock: **{pending['value']}**")

    cancel_col, confirm_col = st.columns(2)

    with cancel_col:
        if button("Cancel", key="admin_cancel"):
            st.session_state.pending_admin = None
            st.rerun()

    with confirm_col:
        if button("Confirm", type="primary", key="admin_confirm"):
            name = item["name"]

            if action == "delete":
                del products[product_id]
                st.session_state.selected_admin = None
                set_message("success", f"{name} was deleted.")
            elif action == "price":
                item["price"] = pending["value"]          # only the price changes
                set_message("success", f"Price of {name} updated to {money(pending['value'])}.")
            elif action == "stock":
                item["stock"] = pending["value"]          # only the stock changes
                st.session_state.draft_stock = pending["value"]
                set_message("success", f"Stock of {name} updated to {pending['value']}.")

            st.session_state.pending_admin = None
            st.rerun()


def delete_panel(product_id):
    item = st.session_state.admin_products[product_id]

    with st.container(border=True):
        show_html('<span class="slide-panel"></span>')
        st.subheader(f"Delete {item['name']}")
        show_message()

        if st.session_state.pending_admin is not None:
            admin_confirm_block(product_id)
        else:
            st.write(f"Selected product: **{item['name']}**")
            if button("Delete Selected Product", type="primary", key="adel_go"):
                st.session_state.pending_admin = {"action": "delete"}
                st.rerun()


def price_panel(product_id):
    item = st.session_state.admin_products[product_id]

    with st.container(border=True):
        show_html('<span class="slide-panel"></span>')
        st.subheader(f"Update price: {item['name']}")
        show_message()

        if st.session_state.pending_admin is not None:
            admin_confirm_block(product_id)
        else:
            st.write(f"Current price: **{money(item['price'])}**")

            # number_input only accepts numbers and has its own - and + buttons.
            new_price = st.number_input(
                "New price (₹)",
                min_value=0.01,
                value=float(item["price"]),
                step=1.0,
                format="%.2f",
                key=f"price_input_{product_id}_{item['price']}",
            )
            new_price = round(float(new_price), 2)

            if button("Review Price Update", type="primary", key="price_review"):
                if new_price <= 0:
                    st.error("Price must be greater than zero.")
                elif new_price == item["price"]:
                    st.error("The new price is the same as the current price.")
                else:
                    st.session_state.pending_admin = {"action": "price", "value": new_price}
                    st.rerun()


def stock_panel(product_id):
    item = st.session_state.admin_products[product_id]

    with st.container(border=True):
        show_html('<span class="slide-panel"></span>')
        st.subheader(f"Update stock: {item['name']}")
        show_message()

        if st.session_state.pending_admin is not None:
            admin_confirm_block(product_id)
        else:
            st.write(f"Current stock: **{item['stock']}**")

            new_stock = stepper("draft_stock", 0, None, "stock")

            ten_minus, ten_plus = st.columns(2)

            with ten_minus:
                if button("− 10", key="stock_minus10", disabled=new_stock <= 0):
                    st.session_state.draft_stock = max(0, new_stock - 10)
                    st.rerun()

            with ten_plus:
                if button("+ 10", key="stock_plus10"):
                    st.session_state.draft_stock = new_stock + 10
                    st.rerun()

            if button("Review Stock Update", type="primary", key="stock_review"):
                if new_stock < 0:
                    st.error("Stock cannot be negative.")
                elif new_stock == item["stock"]:
                    st.error("The new stock is the same as the current stock.")
                else:
                    st.session_state.pending_admin = {"action": "stock", "value": new_stock}
                    st.rerun()


# ==================== HOME PAGE ====================

page = st.session_state.page

if page == "home":

    show_header("A simple grocery store management project", title="ShopFlow – Python")

    show_html(f"""
        <div class="welcome-box">
        <div class="basket-art">{BASKET_ART}</div>
        <div class="welcome-heading">Welcome to ShopFlow</div>
        <p class="welcome-description">
        ShopFlow is a beginner-level Python project created to practise
        Python fundamentals. This web application is a demonstration of
        my original console-based project, redesigned using Streamlit.
        </p>
        </div>
    """)

    st.subheader("Choose Your Preference")

    if button("🛒 Customer", type="primary", key="home_customer"):
        start_customer()

    if button("🧑‍💼 Admin", key="home_admin"):
        start_admin()

    if button("🚪 Exit", key="home_exit"):
        go_to("exit")

    show_html('<div class="footer-note">Designed &amp; Deployed by Hari</div>')


# ==================== EXIT PAGE ====================

elif page == "exit":

    show_header("Thank you for visiting")
    st.success("Thank you for visiting ShopFlow!")

    if button("Back to Home", type="primary", key="exit_home"):
        go_to("home")


# ==================== CUSTOMER MENU ====================

elif page == "customer":

    show_header("Fresh choices. Simple shopping.")

    st.caption(f"Items in cart: {cart_count()}")
    st.subheader("Customer Menu")

    if button("1. View Products", key="c_menu_view"):
        go_to("customer_view")

    if button("2. Search Product", key="c_menu_search"):
        go_to("customer_search")

    if button("3. Add to Cart", key="c_menu_add"):
        go_to("customer_add")

    if button("4. View Cart", key="c_menu_cart"):
        go_to("cart")

    if button("5. Back to Main Menu", key="c_menu_home"):
        go_home()


# ==================== CUSTOMER: VIEW PRODUCTS (display only) ====================

elif page == "customer_view":

    show_header("Customer / View Products")

    if button("← Back to Customer Menu", key="view_back"):
        go_to("customer")

    st.subheader("Our Products")
    show_product_grid(st.session_state.customer_products)


# ==================== CUSTOMER: SEARCH PRODUCT (browse and select) ====================

elif page == "customer_search":

    show_header("Customer / Search Product")

    if button("← Back to Customer Menu", key="search_back"):
        go_to("customer")

    st.subheader("Browse and select a product")
    st.caption("Press Select on a product. Its details open right below it.")

    show_product_grid(st.session_state.customer_products,
                      "selected_customer", "search", search_panel)


# ==================== CUSTOMER: ADD TO CART ====================

elif page == "customer_add":

    show_header("Customer / Add to Cart")

    if button("← Back to Customer Menu", key="add_back"):
        go_to("customer")

    products = st.session_state.customer_products

    st.caption(f"Items in cart: {cart_count()}")
    st.subheader("Choose a product")
    st.caption("Press Select on a product. The quantity box opens right below it.")

    if st.session_state.selected_customer not in products:
        show_message()

    show_product_grid(products, "selected_customer", "add", add_panel)


# ==================== CUSTOMER: CART ====================

elif page == "cart":

    show_header("Customer / Your Cart")

    if button("← Back to Customer Menu", key="cart_back"):
        go_to("customer")

    products = st.session_state.customer_products
    cart = st.session_state.customer_cart

    st.subheader("Your Shopping Cart")

    if not cart:
        st.info("Your cart is empty.")
    else:
        grand_total = 0

        for product_id in list(cart.keys()):
            item = products[product_id]
            quantity = cart[product_id]
            line_total = item["price"] * quantity
            grand_total += line_total

            with st.container(border=True):
                st.markdown(f"**{item['name']}**")
                st.write(f"Unit price: {money(item['price'])}")
                st.write(f"Quantity: {quantity}")
                st.write(f"Line total: **{money(line_total)}**")

                minus_col, plus_col, remove_col = st.columns(3)

                with minus_col:
                    if button("− 1", key=f"minus_{product_id}"):
                        item["stock"] += 1            # one item goes back to stock
                        if quantity > 1:
                            cart[product_id] -= 1
                        else:
                            del cart[product_id]
                        st.rerun()

                with plus_col:
                    # Disabled when no stock is left.
                    if button("+ 1", key=f"plus_{product_id}",
                              disabled=item["stock"] <= 0):
                        cart[product_id] += 1
                        item["stock"] -= 1
                        st.rerun()

                with remove_col:
                    if button("Remove", key=f"remove_{product_id}"):
                        item["stock"] += quantity     # everything goes back to stock
                        del cart[product_id]
                        st.rerun()

                if item["stock"] <= 0:
                    st.caption("No more stock available for this product.")

        show_html('<hr class="section-line">')
        st.subheader(f"Grand Total: {money(grand_total)}")

        if button("Complete Order / Payment", type="primary", key="cart_checkout"):
            go_to("checkout")


# ==================== CUSTOMER: CHECKOUT ====================

elif page == "checkout":

    show_header("Customer / Checkout")

    products = st.session_state.customer_products
    cart = st.session_state.customer_cart

    if st.session_state.checkout_done:

        order = st.session_state.order

        st.success("Your order has been placed!")
        st.write(f"Thank you, **{order['name']}**.")
        st.write(
            "Your order and payment instructions can be shared using the "
            "contact details you provided. Please complete the payment "
            "separately with the store."
        )
        st.warning(
            "Payment is NOT processed or verified by this application. "
            "The store will confirm your payment separately."
        )
        st.write(f"Order amount: **{money(order['total'])}**")

        if button("Continue Shopping", type="primary", key="checkout_continue"):
            go_to("customer")

    elif not cart:

        st.info("Your cart is empty.")

        if button("← Back to Customer Menu", key="checkout_empty_back"):
            go_to("customer")

    else:

        if button("← Back to Cart", key="checkout_back"):
            go_to("cart")

        total = sum(products[pid]["price"] * qty for pid, qty in cart.items())

        st.subheader("Customer Details")
        st.write(f"Order total: **{money(total)}**")

        with st.form("checkout_form"):
            customer_name = st.text_input("Name", placeholder="Enter your name")
            customer_email = st.text_input("Email", placeholder="Enter your email address")
            customer_phone = st.text_input("Phone number", placeholder="Enter your 10-digit phone number")
            submitted = submit_button("Place Order", type="primary")

        if submitted:
            name = customer_name.strip()
            email = customer_email.strip()
            phone = customer_phone.strip()

            email_ok = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
            phone_ok = re.fullmatch(r"[0-9]{10}", phone, re.ASCII)

            if not name:
                st.error("Please enter your name.")
            elif not email_ok:
                st.error("Please enter a valid email address (example: name@example.com).")
            elif not phone_ok:
                st.error("Please enter a valid 10-digit phone number (digits only).")
            else:
                st.session_state.order = {
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "total": total,
                }
                # The cart is cleared, but stock is NOT restored.
                st.session_state.customer_cart = {}
                st.session_state.checkout_done = True
                st.rerun()


# ==================== ADMIN MENU ====================

elif page == "admin":

    show_header("Admin Dashboard")

    st.subheader("Admin Menu")

    if button("1. View Products", key="a_menu_view"):
        go_to("admin_view")

    if button("2. Add Product", key="a_menu_add"):
        go_to("admin_add")

    if button("3. Delete Product", key="a_menu_delete"):
        go_to("admin_delete")

    if button("4. Update Price", key="a_menu_price"):
        go_to("admin_price")

    if button("5. Update Stock", key="a_menu_stock"):
        go_to("admin_stock")

    if button("6. Back to Main Menu", key="a_menu_home"):
        go_home()


# ==================== ADMIN: VIEW PRODUCTS (display only) ====================

elif page == "admin_view":

    show_header("Admin / View Products")

    if button("← Back to Admin Panel", key="aview_back"):
        go_to("admin")

    st.subheader("Product List")
    show_product_grid(st.session_state.admin_products)


# ==================== ADMIN: ADD PRODUCT ====================

elif page == "admin_add":

    show_header("Admin / Add Product")

    if button("← Back to Admin Panel", key="aadd_back"):
        go_to("admin")

    show_message()

    products = st.session_state.admin_products

    st.subheader("Add a New Product")

    # The counter changes after each success, which gives a fresh empty form.
    count = st.session_state.add_form_count

    with st.form(f"add_product_form_{count}"):
        product_name = st.text_input("Product name", placeholder="Enter product name")
        product_price = st.number_input("Price (₹)", min_value=0.01, value=10.0,
                                        step=1.0, format="%.2f")
        product_stock = st.number_input("Available stock", min_value=0, value=10, step=1)
        submitted = submit_button("Add Product", type="primary")

    if submitted:
        name = product_name.strip()
        existing_names = [p["name"].strip().lower() for p in products.values()]

        if not name:
            st.error("Product name cannot be empty.")
        elif name.lower() in existing_names:
            st.error("This product already exists. Please use a different name.")
        elif product_price <= 0:
            st.error("Price must be greater than zero.")
        elif product_stock < 0:
            st.error("Stock cannot be negative.")
        else:
            new_id = st.session_state.next_product_id
            products[new_id] = {
                "name": name.upper(),
                "price": round(float(product_price), 2),
                "stock": int(product_stock),
                "art": "unknown",          # question-mark picture
            }
            st.session_state.next_product_id += 1
            st.session_state.add_form_count += 1
            set_message("success", f"{name.upper()} was added successfully.")
            st.rerun()

    show_html('<hr class="section-line">')
    st.subheader("Current Products")
    show_product_grid(products)


# ==================== ADMIN: DELETE PRODUCT ====================

elif page == "admin_delete":

    show_header("Admin / Delete Product")

    if button("← Back to Admin Panel", key="adel_back"):
        go_to("admin")

    products = st.session_state.admin_products

    st.subheader("Select a product to delete")
    st.caption("Press Select on a product. The delete button opens right below it.")

    if st.session_state.selected_admin not in products:
        show_message()

    show_product_grid(products, "selected_admin", "adel", delete_panel)


# ==================== ADMIN: UPDATE PRICE ====================

elif page == "admin_price":

    show_header("Admin / Update Price")

    if button("← Back to Admin Panel", key="aprice_back"):
        go_to("admin")

    products = st.session_state.admin_products

    st.subheader("Select a product")
    st.caption("Press Select on a product. The price box opens right below it.")

    if st.session_state.selected_admin not in products:
        show_message()

    show_product_grid(products, "selected_admin", "aprice", price_panel)


# ==================== ADMIN: UPDATE STOCK ====================

elif page == "admin_stock":

    show_header("Admin / Update Stock")

    if button("← Back to Admin Panel", key="astock_back"):
        go_to("admin")

    products = st.session_state.admin_products

    st.subheader("Select a product")
    st.caption("Press Select on a product. The stock box opens right below it.")

    if st.session_state.selected_admin not in products:
        show_message()

    show_product_grid(products, "selected_admin", "astock", stock_panel)
        

