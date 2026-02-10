class Menu():
    def __init__(self):
        self.menu = {
            1: "チュートリアル",
            2: "遊ぶ",
            3: "ランキング",
            4: "終了"
        }
    def select_menu(self):
        indicator = 0
        while True:
            for num,abstruct in zip(self.menu.keys(),self.menu.values()):
                print(f"{num}) {abstruct}")
            indicator = int(input(">>> "))
            if indicator in self.menu.keys():
                break
        return indicator
