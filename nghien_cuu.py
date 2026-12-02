import random
import timeit
import platform

N = 200000
NUMBER = 10
random.seed(42)

def measure(data):
    elapsed = timeit.timeit(lambda: sorted(data), number=NUMBER)
    return elapsed / NUMBER * 1000

sorted_data = list(range(N))
random_data = sorted_data.copy()
random.shuffle(random_data)
reversed_data = sorted_data[::-1]
nearly_sorted = sorted_data.copy()

positions = random.sample(range(N), N // 100)
for i in range(0, len(positions), 2):
    a = positions[i]
    b = positions[i + 1]
    nearly_sorted[a], nearly_sorted[b] = nearly_sorted[b], nearly_sorted[a]

print('Python:', platform.python_version())
print('Hệ điều hành:', platform.system())
print('\nDữ liệu 200.000 số | Thời gian sorted (ms)')
print(f'Ngẫu nhiên | {measure(random_data):.2f}')
print(f'Đã xếp | {measure(sorted_data):.2f}')
print(f'Xếp ngược | {measure(reversed_data):.2f}')
print(f'Đã xếp, đảo 1% | {measure(nearly_sorted):.2f}')

players = [
    ['ShadowFox', 2350],
    ['Bông', 1980],
    ['KiraVN', 2350],
    ['Zed99', 1980]
]
ranked = sorted(players, key=lambda player: player[1], reverse=True)
print('\n===== MINH HỌA TÍNH ỔN ĐỊNH =====')
print('Trước sắp xếp:')
for player in players:
    print(player)
print('\nSau sắp xếp:')
for player in ranked:
    print(player) 