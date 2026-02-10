import random
import time

# import phactrize
from phactrize.globals import get_globals
from phactrize.game.rank import Ranking
from phactrize.game.menu import Menu
from phactrize.analyze import calculate,construct_fact_pair,construct_syntax
from phactrize.mathf import int_div,is_prime


def main_game():

    start_time = time.time()
    # グローバル変数
    globals = get_globals()
    rank = Ranking(globals["RANKING_DATA"])
    score = 0
    while time.time() - start_time < globals["MAX_TIME"]:
        n = random.randint(globals["MIN"],globals["MAX"])
        while n != 1 and time.time() - start_time < globals["MAX_TIME"]:
            print(n)
            try:
                p = calculate(
                    construct_syntax(input("> "))
                )
                n = int_div(n,p)
                score += p
            except Exception as e:
                print(e)
    print("終了!")
    print(f"得点は{score}ポイント")
    name = ""
    while True:
        name = input("名前 > ")
        if "," not in name:
            break
        print("この名前は使えません")
    rank.add_ranking(name,score)


if __name__ == "__main__":
    m = Menu()
    while True:
        index = m.select_menu()
        if index == 2:
            main_game()
        elif index == 3:
            globals = get_globals()
            rank = Ranking(globals["RANKING_DATA"])
            rank.show_ranking()
        elif index == 4:
            exit(0)