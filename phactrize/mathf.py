from .errors import ValueIsNotPrime,CannotIntDivide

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