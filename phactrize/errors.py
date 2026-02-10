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