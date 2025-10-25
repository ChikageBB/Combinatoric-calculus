import math
from decimal import Decimal
from typing import Tuple, Union

# Размещения без повторений
def arrangement_no_rep(n: int, k: int) -> int:
    if k > n:
        raise ValueError("n должно быть больше или равно k")
    return math.perm(n, k)

# Размещения с повторениями
def arrangement_with_rep(n: int, k: int) -> int:
    return n ** k

# Перестановки без повторений
def permutation_no_rep(n: int) -> int:
    if n < 0:
        raise ValueError("n должно быть больше или равно 0")
    return math.factorial(n)

# Перестановки с повторениями
def permutation_with_rep(parts):
    if not parts:
        raise ValueError("Введите n₁,n₂,…,nₖ через запятую")

    for p in parts:
        if p < 0:
            raise ValueError("nᵢ не может быть отрицательным")

    n = sum(parts)
    denom = math.prod(math.factorial(p) for p in parts)
    return math.factorial(n) // denom

# Сочетания без повторений
def combinations_no_rep(n: int, k: int) -> int:
    if k > n:
        raise ValueError("n должно быть больше или равно k")
    return math.comb(n, k)

# Сочетания с повторениями
def combinations_with_rep(n: int, k: int) -> int:
    if n == 0 and k > 0:
        raise ValueError("n должно быть больше 0, если k > 0")
    return math.comb(n + k - 1, k)

# ---------- Урновые модели ----------

# Все k извлеченные - меченные
def hypergeom_all_marked(n: int, m: int, k: int) -> Tuple[Union[Decimal, float], str]:
    if m > n: raise ValueError("m не может быть больше n")
    if k > n: raise ValueError("k не может быть больше n")
    num, den = math.comb(m, k), math.comb(n, k)
    prob =  Decimal(num) / Decimal(den)
    return prob, f"P = C({m},{k}) / C({n},{k}) = {num}/{den}"

# ровно r меченных
def hypergeom_exact_r(n: int, m: int, k: int, r: int) -> Tuple[Union[Decimal, float], str]:
    if m > n: raise ValueError("m не может быть больше n")
    if k > n: raise ValueError("k не может быть больше n")
    if r > k: raise ValueError("r не может быть больше k")
    num = math.comb(m, r) * math.comb(n - m, k - r)
    den = math.comb(n, k)
    prob = Decimal(num) / Decimal(den)
    return prob, f"P = [C({m},{r}) * C({n-m},{k-r})] / C({n},{k}) = {num}/{den}"

