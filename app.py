import streamlit as st
from copy import deepcopy
import re


st.set_page_config(
    page_title="ShopFlow - Python",
    page_icon="🛒",
    layout="wide"
)


# -------------------- DEFAULT STORE DATA --------------------

DEFAULT_PRODUCTS = {
    1: {"name": "MILK", "price": 40.0, "stock": 20, "image": "🥛"},
    2: {"name": "EGG", "price": 7.0, "stock": 70, "image": "🥚"},
    3: {"name": "WATER BOTTLE", "price": 20.0, "stock": 50, "image": "💧"},
    4: {"name": "SOFT DRINK", "price": 20.0, "stock": 40, "image": "🥤"},
    5: {"name": "COOKIES", "price": 10.0, "stock": 65, "image": "🍪"},
    6: {"name": "CHIPS", "price": 10.0, "stock": 75, "image": "🍟"}
}


# -------------------- PAGE DESIGN --------------------

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f0fdf4 0%, #effaff 100%);
        color: #173b2b;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    h1, h2, h3 {
        color: #14532d;
    }

    .shop-title {
        color: #14532d;
        font-size: 2.35rem;
        font-weight: 850;
        letter-spacing: -1px;
        margin-bottom: 0;
    }

    .shop-tagline {
        color: #39835c;
        font-size: 0.98rem;
        margin-top: 2px;
    }

    .welcome-box {
        background: linear-gradient(120deg, #dcfce7, #e0f2fe);
        border: 1px solid #bbf7d0;
        border-radius: 22px;
        padding: 28px;
        margin-top: 12px;
        margin-bottom: 20px;
    }

    .welcome-art {
        font-size: 5rem;
        text-align: center;
        padding: 15px 0;
    }

    .product-card {
        background: #ffffff;
        border: 1px solid #d1fae5;
        border-radius: 17px;
        padding: 15px 12px 12px 12px;
        text-align: center;
        min-height: 150px;
        box-shadow: 0 3px 12px rgba(20, 83, 45, 0.06);
    }

    .product-picture {
        font-size: 2.7rem;
        line-height: 1.4;
    }

    .product-name {
        color: #14532d;
        font-weight: 800;
        font-size: 1rem;
        margin-top: 4px;
    }

    .product-info {
        color: #47705b;
        font-size: 0.88rem;
        margin-top: 5px;
    }

    .section-line {
        border: 0;
        border-top: 2px solid #bbf7d0;
        margin: 8px 0 22px 0;
    }

    div.stButton > button {
        border-radius: 11px;
        border: 1px solid #86efac;
        background: #dcfce7;
        color: #14532d;
        font-weight: 650;
        min-height: 2.55rem;
    }

    div.stButton > button:hover {
        border-color: #38bdf8;
        background: #e0f2fe;
        color: #075985;
    }

    div.stButton > button[kind="primary"] {
        background: #166534;
        border-color: #166534;
        color: white;
    }

    div.stButton > button[kind="primary"]:hover {
        background: #15803d;
        border-color: #15803d;
        color: white;
    }

    .footer-note {
        text-align: center;
        color: #54806a;
        font-size: 0.88rem;
        padding-top: 22px;
    }

    .small-note {
        color: #527565;
        font-size: 0.9rem;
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
    st.markdown('<div class="shop-title">ShopFlow</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="shop-tagline">{subtitle}</div>',
        unsafe_allow_html=True
    )
    st.markdown('<hr class="section-line">', unsafe_allow_html=True)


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


def product_grid(products, mode):
    product_ids = list(products.keys())

    if not product_ids:
        st.info("There are no products available.")
        return

    columns = st.columns(3)

    for index, product_id in enumerate(product_ids):
        item = products[product_id]

        with columns[index % 3]:
            st.markdown(
                f"""
                <div class="product-card">
                    <div class="product-picture">{item.get("image", "❔")}</div>
                    <div class="product-name">{item["name"]}</div>
                    <div class="product-info">{money(item["price"])}</div>
                    <div class="product-info">Stock: {item["stock"]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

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
    total = item["price"] * quantity

    st.write(f"**Product:** {item['name']}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Total amount:** {money(total)}")
    st.write("Do you want to add this product to your cart?")

    left, right = st.columns(2)

    with left:
        if st.button("Cancel", use_container_width=True):
            st.session_state.selected_customer_product = None
            st.rerun()

    with right:
        if st.button("Confirm", type="primary", use_container_width=True):
            if quantity <= item["stock"]:
                st.session_state.customer_cart[product_id] = (
                    st.session_state.customer_cart.get(product_id, 0) + quantity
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
def confirm_admin_dialog(action, product_id, new_value):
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
            st.session_state.admin_action = None
            st.rerun()

    with right:
        if st.button("Confirm", type="primary", use_container_width=True):
            if action == "delete":
                del products[product_id]
            elif action == "price":
                products[product_id]["price"] = float(new_value)
            elif action == "stock":
                products[product_id]["stock"] = int(new_value)

            st.session_state.admin_action = None
            st.session_state.selected_admin_product = None
            st.session_state.admin_message = "Product details updated successfully."
            st.rerun()


# -------------------- WELCOME PAGE --------------------

if st.session_state.page == "home":

    st.markdown('<div class="shop-title">ShopFlow – Python</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="shop-tagline">A simple grocery store management project</div>',
        unsafe_allow_html=True
    )

    st.markdown('<hr class="section-line">', unsafe_allow_html=True)

    st.markdown("""
    <div class="welcome-box">
        <div class="welcome-art">🧺 🥬 🍎 🥛</div>
        <h2 style="text-align:center;">Welcome to ShopFlow</h2>
        <p style="text-align:center; color:#315c45; font-size:1.02rem;">
            ShopFlow is a beginner-level Python project created to practise
            Python fundamentals. This web application is a demonstration of
            my original console-based project, redesigned using Streamlit.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Choose your preference")

    first, second, third = st.columns(3)

    with first:
        if st.button("🛒  Customer", type="primary", use_container_width=True):
            start_customer()
            st.rerun()

    with second:
        if st.button("🧑‍💼  Admin", use_container_width=True):
            start_admin()
            st.rerun()

    with third:
        if st.button("🚪  Exit", use_container_width=True):
            st.session_state.page = "exit"
            st.rerun()

    st.markdown(
        '<div class="footer-note">Designed &amp; Deployed by Hari</div>',
        unsafe_allow_html=True
    )


# -------------------- EXIT PAGE --------------------

elif st.session_state.page == "exit":
    st.markdown('<div class="shop-title">ShopFlow</div>', unsafe_allow_html=True)
    st.markdown('<hr class="section-line">', unsafe_allow_html=True)
    st.success("Thank you for visiting ShopFlow!")
    st.write("You can close this page now.")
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

    cart_col, = st.columns(1)
    with cart_col:
        if st.button("View Cart", use_container_width=True):
            st.session_state.page = "cart"
            st.rerun()

    if st.button("Back to Main Menu"):
        go_home()
        st.rerun()

    st.markdown('<hr class="section-line">', unsafe_allow_html=True)
    st.subheader("Available Products")
    product_grid(st.session_state.customer_products, "customer")


# -------------------- CUSTOMER VIEW PRODUCTS --------------------

elif st.session_state.page == "customer_view":
    show_header("Customer / View Products")

    if st.button("← Back to Customer Menu"):
        st.session_state.page = "customer"
        st.rerun()

    st.subheader("Our Products")
    product_grid(st.session_state.customer_products, "view")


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
        st.markdown("---")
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
            st.write(f"Total: **{money(item['price'] * quantity)}**")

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
                st.markdown(f"**{item['image']}  {item['name']}**")
                st.write(f"Unit price: {money(item['price'])}")
                st.write(f"Quantity: {quantity}")
                st.write(f"Line total: **{money(line_total)}**")

                minus, plus, remove = st.columns(3)

                with minus:
                    if st.button("− 1", key=f"minus_{product_id}", use_container_width=True):
                        if cart[product_id] > 1:
                            cart[product_id] -= 1
                            item["stock"] += 1
                        else:
                            del cart[product_id]
                            item["stock"] += 1
                        st.rerun()

                with plus:
                    if st.button("+ 1", key=f"plus_{product_id}", use_container_width=True):
                        if item["stock"] > 0:
                            cart[product_id] += 1
                            item["stock"] -= 1
                        else:
                            st.warning("No more stock available.")
                        st.rerun()

                with remove:
                    if st.button("Remove", key=f"remove_{product_id}", use_container_width=True):
                        item["stock"] += cart[product_id]
                        del cart[product_id]
                        st.rerun()

        st.markdown("---")
        st.subheader(f"Grand Total: {money(grand_total)}")

        if st.button("Complete Order", type="primary", use_container_width=True):
            st.session_state.page = "checkout"
            st.rerun()


# -------------------- CHECKOUT --------------------

elif st.session_state.page == "checkout":
    show_header("Customer / Checkout")

    if st.button("← Back to Cart"):
        st.session_state.page = "cart"
        st.rerun()

    cart = st.session_state.customer_cart
    products = st.session_state.customer_products

    total = sum(products[pid]["price"] * qty for pid, qty in cart.items())

    st.subheader("Customer Details")
    st.write(f"Order total: **{money(total)}**")

    with st.form("checkout_form"):
        customer_name = st.text_input("Name")
        customer_email = st.text_input("Email")
        customer_phone = st.text_input("Phone number")

        submitted = st.form_submit_button("Place Order", type="primary")

    if submitted:
        email_ok = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", customer_email.strip())
        phone_ok = customer_phone.strip().isdigit() and len(customer_phone.strip()) == 10

        if not customer_name.strip():
            st.error("Please enter your name.")
        elif not email_ok:
            st.error("Please enter a valid email address.")
        elif not phone_ok:
            st.error("Please enter a valid 10-digit phone number.")
        elif not cart:
            st.error("Your cart is empty.")
        else:
            st.session_state.customer_cart = {}
            st.session_state.checkout_done = True
            st.session_state.order_name = customer_name.strip()
            st.session_state.order_email = customer_email.strip()
            st.session_state.order_phone = customer_phone.strip()
            st.session_state.order_total = total
            st.rerun()

    if st.session_state.checkout_done:
        st.success("Your order has been placed!")
        st.write(f"Thank you, **{st.session_state.order_name}**.")
        st.write(
            "Your order details can be shared using the contact information "
            "you provided. Please complete the payment separately with the store."
        )
        st.warning("Payment is not processed or verified by this application.")
        st.write(f"Order amount: **{money(st.session_state.order_total)}**")

        if st.button("Continue Shopping", type="primary"):
            st.session_state.checkout_done = False
            st.session_state.page = "customer"
            st.rerun()


# -------------------- ADMIN MAIN MENU --------------------

elif st.session_state.page == "admin":
    show_header("Admin Dashboard")

    if "admin_message" in st.session_state:
        st.success(st.session_state.admin_message)
        del st.session_state.admin_message

    st.subheader("Admin Menu")

    a, b, c = st.columns(3)

    with a:
        if st.button("View Products", use_container_width=True):
            st.session_state.page = "admin_view"
            st.rerun()

    with b:
        if st.button("Add Product", use_container_width=True):
            st.session_state.page = "admin_add"
            st.rerun()

    with c:
        if st.button("Delete Product", use_container_width=True):
            st.session_state.page = "admin_delete"
            st.rerun()

    d, e = st.columns(2)

    with d:
        if st.button("Update Price", use_container_width=True):
            st.session_state.page = "admin_price"
            st.rerun()

    with e:
        if st.button("Update Stock", use_container_width=True):
            st.session_state.page = "admin_stock"
            st.rerun()

    if st.button("Back to Main Menu"):
        go_home()
        st.rerun()

    st.markdown('<hr class="section-line">', unsafe_allow_html=True)
    st.subheader("Current Product List")
    product_grid(st.session_state.admin_products, "view")


# -------------------- ADMIN VIEW PRODUCTS --------------------

elif st.session_state.page == "admin_view":
    show_header("Admin / View Products")

    if st.button("← Back to Admin Panel"):
        st.session_state.page = "admin"
        st.rerun()

    st.subheader("Product List")
    product_grid(st.session_state.admin_products, "view")


# -------------------- ADMIN ADD PRODUCT --------------------

elif st.session_state.page == "admin_add":
    show_header("Admin / Add Product")

    if st.button("← Back to Admin Panel"):
        st.session_state.page = "admin"
        st.rerun()

    st.subheader("Add a New Product")

    with st.form("add_product_form"):
        product_name = st.text_input("Product name")
        product_price = st.text_input("Price (₹)")
        product_stock = st.text_input("Available stock")

        submitted = st.form_submit_button("Add Product", type="primary")

    if submitted:
        existing_names = [
            item["name"].strip().lower()
            for item in st.session_state.admin_products.values()
        ]

        try:
            price_value = float(product_price)
            stock_value = int(product_stock)

            if not product_name.strip():
                st.error("Please enter a product name.")
            elif product_name.strip().lower() in existing_names:
                st.error("This product already exists.")
            elif price_value <= 0:
                st.error("Price must be greater than zero.")
            elif stock_value < 0:
                st.error("Stock cannot be negative.")
            else:
                new_id = st.session_state.next_product_id
                st.session_state.admin_products[new_id] = {
                    "name": product_name.strip().upper(),
                    "price": price_value,
                    "stock": stock_value,
                    "image": "❔"
                }
                st.session_state.next_product_id += 1
                st.success("New product added successfully.")
                st.rerun()

        except ValueError:
            st.error("Enter a valid number for price and stock.")

    st.markdown("---")
    st.subheader("Current Products")
    product_grid(st.session_state.admin_products, "view")


# -------------------- ADMIN DELETE PRODUCT --------------------

elif st.session_state.page == "admin_delete":
    show_header("Admin / Delete Product")

    if st.button("← Back to Admin Panel"):
        st.session_state.page = "admin"
        st.session_state.selected_admin_product = None
        st.rerun()

    st.subheader("Select a product to delete")
    products = st.session_state.admin_products
    product_grid(products, "admin")

    selected_id = st.session_state.selected_admin_product

    if selected_id is not None and selected_id in products:
        st.markdown("---")
        st.write(f"Selected product: **{products[selected_id]['name']}**")

        if st.button("Delete Selected Product", type="primary"):
            confirm_admin_dialog("delete", selected_id, None)


# -------------------- ADMIN UPDATE PRICE --------------------

elif st.session_state.page == "admin_price":
    show_header("Admin / Update Price")

    if st.button("← Back to Admin Panel"):
        st.session_state.page = "admin"
        st.session_state.selected_admin_product = None
        st.rerun()

    st.subheader("Select a product")
    products = st.session_state.admin_products
    product_grid(products, "admin")

    selected_id = st.session_state.selected_admin_product

    if selected_id is not None and selected_id in products:
        item = products[selected_id]
        st.markdown("---")
        st.write(f"Selected product: **{item['name']}**")
        st.write(f"Previous price: **{money(item['price'])}**")

        with st.form(f"price_form_{selected_id}"):
            new_price = st.text_input("Enter updated price (₹)")
            submitted = st.form_submit_button("Review Price Update")

        if submitted:
            try:
                price_value = float(new_price)
                if price_value <= 0:
                    st.error("Price must be greater than zero.")
                else:
                    confirm_admin_dialog("price", selected_id, price_value)
            except ValueError:
                st.error("Please enter a valid positive number.")


# -------------------- ADMIN UPDATE STOCK --------------------

elif st.session_state.page == "admin_stock":
    show_header("Admin / Update Stock")

    if st.button("← Back to Admin Panel"):
        st.session_state.page = "admin"
        st.session_state.selected_admin_product = None
        st.rerun()

    st.subheader("Select a product")
    products = st.session_state.admin_products
    product_grid(products, "admin")

    selected_id = st.session_state.selected_admin_product

    if selected_id is not None and selected_id in products:
        item = products[selected_id]
        st.markdown("---")
        st.write(f"Selected product: **{item['name']}**")
        st.write(f"Previous stock: **{item['stock']}**")

        with st.form(f"stock_form_{selected_id}"):
            new_stock = st.text_input("Enter updated stock quantity")
            submitted = st.form_submit_button("Review Stock Update")

        if submitted:
            try:
                stock_value = int(new_stock)
                if stock_value < 0:
                    st.error("Stock cannot be negative.")
                else:
                    confirm_admin_dialog("stock", selected_id, stock_value)
            except ValueError:
                st.error("Please enter a valid whole number.")

