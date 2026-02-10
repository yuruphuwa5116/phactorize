import pathlib
import re
import random
import time

# エラー定義
class BaseIsNotPrime(Exception):
    def __init__(self, value,):
        self.value = value
        super().__init__()
    def __str__(self):
        return (
            f"底 {self.value} が素数ではありません"
        )

class ValueIsNotPrime(Exception):
    def __init__(self, value):
        self.value = value
        super().__init__()
    def __str__(self):
        return (f"{self.value} は素数ではありません")

class CannotIntDivide(Exception):
    def __init__(self, a,b):
        self.a = a
        self.b = b
        super().__init__()
    
    def __str__(self):
        return (f"{self.b} は {self.a} の約数ではありません")

class FormulaSyntaxError(Exception):
    def __init__(self,value):
        self.value = value
        super().__init__()
    def __str__(self):
        return (f"式の形が不適切です : {self.value}")
    
class Ranking():
    def __init__(self,save_file_path):
        self.save_file_path = save_file_path
    def show_ranking(self):
        data = {}
        with open(pathlib.Path(self.save_file_path)) as f:
            for l in f:
                name,score = l.split(",")
                data[name] = int(score)
            sorted_data = sorted(data.items(),key=lambda x : x[1],reverse=True)
            rank_counter = 1
            show_range = []
            if len(sorted_data) <= 5:
                show_range = sorted_data
            else:
                show_range = sorted_data[:5]
            for i in show_range:
                print(f"{rank_counter}位\t{i[0]}\t{i[1]}ポイント")
                rank_counter += 1
    
    def add_ranking(self,name,score):
        with open(pathlib.Path(self.save_file_path),mode="a") as f:
            f.write(f"{name},{score}\n")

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

# 入力された式の構文解析
def analyze_formula(formula):
    no_space = formula.replace(" ","")
    formula_regrex = re.compile(r"^[0-9]+([*^][0-9]+)*$")
    if formula_regrex.match(no_space):
        # 式の形が適切ならフォーマットして構文解析に進む
        try:
            return construct_syntax(formula)
        except BaseIsNotPrime as e:
            print(e)
    else:
        raise FormulaSyntaxError(formula)

# 入力された式を構文解析しやすい形に変換する
def construct_syntax(formula):
    # スペース削除
    formatted = formula.replace(" ","")
    # * で分割
    exp_pairs = formatted.split("*")
    syntax = []
    try:
        for pair in exp_pairs:
            syntax.append(construct_fact_pair(pair))
    except BaseIsNotPrime as e:
        raise BaseIsNotPrime(e.value)
    else:
        return syntax

# "a^b"のような文字列を[a,b]のような配列にする
def construct_fact_pair(str_exp:str):
    _str_pair = str_exp
    # 冪乗表記がなければ ^1 (1乗を追加)
    if "^" not in str_exp:
        _str_pair = str_exp + "^1"
    pair = [int(i) for i in _str_pair.split("^")]
    try:
        is_prime(pair[0])
    except ValueIsNotPrime:
        raise BaseIsNotPrime(pair[0])
    else:
        return pair

def calculate(syntax):
    ans = 1
    for pair in syntax:
        ans *= pair[0]**pair[1]
    return ans

# 素数判定
def is_prime(n):
    def __inner__(n):
        i = 3
        if n == 0 or n == 1:
            return False
        elif n == 2:
            return True
        elif n % 2 == 0:
            return False
        else:
            while i*i < n:
                if n % i == 0:
                    return False
                i += 2
        return True
    if __inner__(n):
        return True
    else:
        raise ValueIsNotPrime(n)
    
def int_div(a,b):
    if a % b == 0:
        return a//b
    else:
        raise CannotIntDivide(a,b)

def get_globals():
    return {
        "MAX_TIME":60,
        "MIN":100,
        "MAX":1000,
        "RANKING_DATA":"./rank.csv"
    }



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