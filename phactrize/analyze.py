import re
from .errors import FormulaSyntaxError,BaseIsNotPrime,ValueIsNotPrime
from .mathf import is_prime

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