class NLPEngine:

    def __init__(self):

        self.menu = [
            {
                "id": 1,
                "nama": "Mie Gacoan Lv1",
                "harga": 10000,
                "emoji": "☕"
            },
            {
                "id": 2,
                "nama": "Teh Tarik",
                "harga": 10000,
                "emoji": "🍵"
            },
            {
                "id": 3,
                "nama": "Es Gobak Sodor",
                "harga": 12000,
                "emoji": "🥛"
            },
            {
                "id": 4,
                "nama": "Mie Angel Lv2",
                "harga": 10000,
                "emoji": "⚡"
            }
        ]

    def get_menu(self):
        return self.menu

    def parse_order(self, text):

        text = text.lower()

        results = []

        for item in self.menu:

            if item['nama'].lower() in text:
                results.append(item)

        return results