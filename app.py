import streamlit as st
from fsm import CoffeeFSM

st.set_page_config(
    page_title="Logic Coffee Shop",
    page_icon="☕",
    layout="wide"
)

# session
if "bot" not in st.session_state:
    st.session_state.bot = CoffeeFSM()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Halo! Mau pesan apa hari ini?\n"
                "Ketik 'menu' untuk melihat pilihan."
            )
        }
    ]

bot = st.session_state.bot

# title
st.title("MIE GACOAN - UPGRIS SIDODADI TIMUR")

# tabs
tab1, tab2 = st.tabs([
    "🛒 Chat Pemesanan",
    "📋 Daftar Menu"
])

# =========================
# TAB CHAT
# =========================
with tab1:

    col1, col2 = st.columns([3, 1])

    # chat
    with col1:

        container = st.container(height=500)

        with container:

            for msg in st.session_state.messages:

                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])

        prompt = st.chat_input(
            "Contoh: pesan kopi dan teh"
        )

        if prompt:

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            bot.process(prompt)

            response = bot.response

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

            st.rerun()

    # keranjang
    with col2:

        st.subheader("🛒 Keranjang")

        if len(bot.cart) == 0:
            st.info("Belum ada pesanan")

        else:

            for i, item in enumerate(bot.cart):

                subtotal = (
                    item['qty'] *
                    item['harga']
                )

                st.markdown(
                    f"""
### {i+1}. {item['emoji']} {item['nama']}

{item['qty']} x Rp {item['harga']:,}
= Rp {subtotal:,}
"""
                )

            st.divider()

            st.metric(
                "Total Tagihan",
                f"Rp {bot.calculate_total():,}"
            )

        st.divider()

        st.caption(f"Status Bot : {bot.state.name}")

        if st.button("Reset Sistem"):

            bot.reset()

            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": (
                        "Halo! Mau pesan apa hari ini?\n"
                        "Ketik 'menu' untuk melihat pilihan."
                    )
                }
            ]

            st.rerun()

# =========================
# TAB MENU
# =========================
with tab2:

    st.subheader("Daftar Menu Kami")

    col1, col2 = st.columns(2)

    menu = bot.nlp.get_menu()

    for i, item in enumerate(menu):

        with (col1 if i % 2 == 0 else col2):

            with st.container(border=True):

                st.markdown(
                    f"""
### {item['emoji']} {item['nama']}

Harga  
# Rp {item['harga']:,}
"""
                )