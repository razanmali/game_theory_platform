import numpy as np


GAMES = {
    "Дилемма заключённого": {
        "strategies": ["Сотрудничать", "Предать"],
        "p1": np.array([[3, 0], [5, 1]]),
        "p2": np.array([[3, 5], [0, 1]])
    },
    "Охота на оленя": {
        "strategies": ["Олень", "Заяц"],
        "p1": np.array([[4, 0], [3, 2]]),
        "p2": np.array([[4, 3], [0, 2]])
    }
}


def find_nash(p1, p2):
    eq = []
    for i in range(p1.shape[0]):
        for j in range(p1.shape[1]):
            if p1[i, j] == p1[:, j].max() and p2[i, j] == p2[i, :].max():
                eq.append((i, j))
    return eq


def analyze_game(game):
    p1 = game["p1"]
    p2 = game["p2"]
    strategies = game["strategies"]

    eq = find_nash(p1, p2)

    result = []
    for i, j in eq:
        result.append({
            "p1": strategies[i],
            "p2": strategies[j],
            "payoff1": p1[i, j],
            "payoff2": p2[i, j]
        })

    return result