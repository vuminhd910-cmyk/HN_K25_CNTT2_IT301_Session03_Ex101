import random
import timeit

def make_players():
    return [
        ["ShadowFox", 2350],
        ["KiraVN", 2350],
        ["Tí Nị", 2100],
        ["Bông", 1980],
        ["Zed99", 1980],
        ["MèoMun", 1520]
    ]

def make_big_players(n):
    rng = random.Random(42)
    players = []

    for i in range(n):
        players.append([
            f"Player{i + 1}",
            rng.randint(0, 3000)
        ])

    return players

def top_slow(players, k):
    ranked = players.copy()

    for i in range(len(ranked)):
        for j in range(len(ranked) - i - 1):
            if ranked[j][1] < ranked[j + 1][1]:
                ranked[j], ranked[j + 1] = (
                    ranked[j + 1],
                    ranked[j]
                )

    return ranked[:k]

def rank_slow(players, name):
    ranked = top_slow(players, len(players))
    name = name.strip().casefold()

    for i in range(len(ranked)):
        if ranked[i][0].casefold() == name:
            return i + 1

    return None

def find_player(players, name):
    name = name.strip().casefold()

    for i in range(len(players)):
        if players[i][0].casefold() == name:
            return i

    return None

def top_fast(players, k):
    ranked = sorted(
        players,
        key=lambda player: player[1],
        reverse=True
    )

    return ranked[:k]

def rank_fast(players, name):
    index = find_player(players, name)

    if index is None:
        return None

    score = players[index][1]
    rank = 1

    for i in range(len(players)):

        if players[i][1] > score:
            rank += 1

        elif players[i][1] == score and i < index:
            rank += 1

    return rank

def update_score(players, name, delta):
    name = name.strip()
    index = find_player(players, name)

    if index is None:
        raise ValueError(f"Không có người chơi {name}")

    try:
        delta = int(str(delta))
    except ValueError:
        raise ValueError(
            "Điểm trận phải là số nguyên từ -100 đến 100"
        )

    if delta < -100 or delta > 100:
        raise ValueError(
            "Điểm trận phải là số nguyên từ -100 đến 100"
        )

    new_score = players[index][1] + delta

    if new_score < 0:
        new_score = 0

    players[index][1] = new_score

    return players[index]

def benchmark(sizes=(500, 1000, 2000), number=3):
    result = []

    for n in sizes:
        players = make_big_players(n)

        name = players[-1][0]

        old_time = timeit.timeit(
            lambda: rank_slow(players, name),
            number=number
        )

        new_time = timeit.timeit(
            lambda: rank_fast(players, name),
            number=number
        )

        old_ms = old_time / number * 1000
        new_ms = new_time / number * 1000

        result.append((n, old_ms, new_ms))

    return result 