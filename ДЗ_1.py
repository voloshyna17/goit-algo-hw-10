from __future__ import annotations
from typing import Dict, Iterable, List

# Набор номиналов (можно менять при необходимости)
DEFAULT_COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: Iterable[int] = DEFAULT_COINS) -> Dict[int, int]:
    """
    Жадный алгоритм размена.
    Берём наибольшие доступные номиналы, пока можем.
    Возвращает словарь {номинал: количество}, только для использованных монет.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")

    result: Dict[int, int] = {}
    for c in sorted(coins, reverse=True):
        if amount == 0:
            break
        take = amount // c
        if take:
            result[c] = take
            amount -= c * take

    if amount != 0:
        # На случай, если номиналы не позволяют выдать точную сумму
        raise ValueError("Невозможно выдать точную сумму заданными номиналами")

    return result


def find_min_coins(amount: int, coins: Iterable[int] = DEFAULT_COINS) -> Dict[int, int]:
    """
    Динамическое программирование (минимальное число монет).
    Время: O(amount * k), память: O(amount), где k — число номиналов.
    Возвращает словарь {номинал: количество}, только для использованных монет.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")

    coins = sorted(set(coins))  # на всякий случай уберём дубликаты и отсортируем по возрастанию
    INF = amount + 1

    # dp[x] = минимальное число монет для суммы x
    dp = [0] + [INF] * amount
    # prev[x] = номинал последней монеты, которым оптимально добираем сумму x
    prev = [-1] * (amount + 1)

    for x in range(1, amount + 1):
        best = INF
        best_coin = -1
        for c in coins:
            if c > x:
                break
            cand = dp[x - c] + 1
            if cand < best:
                best = cand
                best_coin = c
        dp[x] = best
        prev[x] = best_coin

    if dp[amount] >= INF:
        raise ValueError("Невозможно выдать точную сумму заданными номиналами")

    # Восстановим состав монет
    res: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        c = prev[cur]
        assert c != -1
        res[c] = res.get(c, 0) + 1
        cur -= c

    # по условию примеры показывают словарь “в любом порядке” — это ок
    return res


def dict_pretty(d: Dict[int, int]) -> str:
    """Удобный вывод словаря монет по убыванию номиналов: {50: 2, 10: 1, 2: 1, 1: 1}"""
    items = sorted(d.items(), key=lambda kv: -kv[0])
    return "{" + ", ".join(f"{k}: {v}" for k, v in items) + "}"


if __name__ == "__main__":
    # Демо из задания
    s = 113
    g = find_coins_greedy(s)
    d = find_min_coins(s)
    print(f"Сумма {s}:")
    print("  Жадный:     ", dict_pretty(g))
    print("  Динамический", dict_pretty(d))

    # Небольшой бенчмарк (опционально)
    import time

    def bench(func, n=20000, step=113):
        start = time.perf_counter()
        for x in range(step, step + n, step):
            func(x, DEFAULT_COINS)
        return time.perf_counter() - start

    ncases = 20000
    t_g = bench(find_coins_greedy, ncases)
    t_d = bench(find_min_coins, ncases // 10)  # DP дороже, возьмём меньше кейсов
    print(f"\nБыстрая прикидка времени (на твоей машине будут другие цифры):")
    print(f"  Greedy  ~ O(k): обработал {ncases} кейсов за {t_g:.3f}s")
    print(f"  DP      ~ O(amount*k): обработал {ncases//10} кейсов за {t_d:.3f}s")