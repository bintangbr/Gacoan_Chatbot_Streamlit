from enum import Enum, auto
from engine import NLPEngine

class State(Enum):
    IDLE = auto()
    ORDERING = auto()
    PAYMENT = auto()
    ERROR = auto()

class CoffeeFSM:

    def __init__(self):

        self.state = State.IDLE
        self.nlp = NLPEngine()
        self.cart = []
        self.response = ""

    def calculate_total(self):
        return sum(
            item['harga'] * item['qty']
            for item in self.cart
        )

    def reset(self):

        self.cart = []
        self.state = State.IDLE
        self.response = ""

    def process(self, text):

        text = text.lower()

        # tampilkan menu
        if "menu" in text:

            menu_text = "☕ MENU KAMI\n\n"

            for item in self.nlp.get_menu():

                menu_text += (
                    f"{item['emoji']} "
                    f"{item['nama']} - "
                    f"Rp {item['harga']}\n"
                )

            self.response = menu_text
            return

        # bayar
        if "bayar" in text:

            total = self.calculate_total()

            self.state = State.PAYMENT

            self.response = (
                f"💳 Total pembayaran Rp {total}\n\n"
                f"Terima kasih sudah memesan."
            )

            return

        # parsing order
        orders = self.nlp.parse_order(text)

        if orders:

            self.state = State.ORDERING

            for item in orders:

                found = False

                for cart in self.cart:

                    if cart['nama'] == item['nama']:
                        cart['qty'] += 1
                        found = True

                if not found:

                    self.cart.append({
                        "nama": item['nama'],
                        "harga": item['harga'],
                        "emoji": item['emoji'],
                        "qty": 1
                    })

            self.response = (
                "✅ Pesanan ditambahkan.\n"
                "Ada lagi? (ketik 'bayar' untuk selesai)"
            )

            return

        self.state = State.ERROR

        self.response = (
            "❌ Pesanan tidak dikenali.\n"
            "Ketik 'menu' untuk melihat daftar menu."
        )