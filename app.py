import streamlit as st

st.set_page_config(page_title="My Digital Store", layout="wide")

# Simple Product Database
products = [
    {"name": "Tech Backpack", "price": 55, "img": "🎒"},
    {"name": "Wireless Mouse", "price": 25, "img": "🖱️"},
    {"name": "Mechanical Keyboard", "price": 85, "img": "⌨️"},
]

if 'cart' not in st.session_state:
    st.session_state.cart = []

st.title("🛒 Modern Shopping Experience")
st.subheader("Developed with Python & Streamlit")

# Layout: Products
cols = st.columns(3)
for i, item in enumerate(products):
    with cols[i]:
        st.markdown(f"### {item['img']} {item['name']}")
        st.write(f"Price: ${item['price']}")
        if st.button(f"Add to Cart", key=i):
            st.session_state.cart.append(item)
            st.toast(f"{item['name']} added!")

# Sidebar: Shopping Cart
with st.sidebar:
    st.header("Your Cart")
    if not st.session_state.cart:
        st.write("Cart is empty.")
    else:
        total = sum(item['price'] for item in st.session_state.cart)
        for item in st.session_state.cart:
            st.write(f"- {item['name']} (${item['price']})")
        st.divider()
        st.write(f"**Total: ${total}**")
        if st.button("Checkout"):
            st.success("Order placed successfully!")