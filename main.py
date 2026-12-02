from xep_hang import (
    make_players,
    find_player,
    top_fast,
    rank_fast,
    update_score,
    benchmark
)


# Hiển thị menu chính
def show_menu():
    print("\n===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


# Chức năng 1: Xem top k
def show_top(players):
    try:
        k = int(input("Số người: "))

        if k <= 0:
            raise ValueError

    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    ranked = top_fast(players, k)

    for i in range(len(ranked)):
        player = ranked[i]
        print(f"{i + 1}. {player[0]} - {player[1]} điểm")


# Chức năng 2: Cập nhật điểm sau trận
def update_player(players):
    name = input("Tên người chơi: ").strip()
    delta = input("Điểm trận (+/-): ")

    try:
        update_score(players, name, delta)

        index = find_player(players, name)
        player = players[index]
        rank = rank_fast(players, name)

        print(
            f"{player[0]} có {player[1]} điểm, "
            f"hạng {rank}/{len(players)}."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


# Chức năng 3: Tra cứu hạng
def search_rank(players):
    name = input("Tên người chơi: ").strip()

    index = find_player(players, name)

    if index is None:
        print(f"Lỗi: Không có người chơi {name}")
        return

    player = players[index]
    rank = rank_fast(players, name)

    print(
        f"Hạng của {player[0]}: "
        f"{rank}/{len(players)} ({player[1]} điểm)."
    )


# Chức năng 4: Đo so sánh hiệu năng
def show_benchmark():
    rows = benchmark()

    previous_old = None
    previous_new = None

    print("n | bản cũ (ms) | bản mới (ms)")

    for n, old_ms, new_ms in rows:

        if previous_old is None:
            print(f"{n} | {old_ms:.2f} | {new_ms:.2f}")

        else:
            old_ratio = old_ms / previous_old
            new_ratio = new_ms / previous_new

            print(
                f"{n} | {old_ms:.2f} (x{old_ratio:.1f}) | "
                f"{new_ms:.2f} (x{new_ratio:.1f})"
            )

        previous_old = old_ms
        previous_new = new_ms


# Chương trình chính
def main():
    players = make_players()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_top(players)

        elif choice == "2":
            update_player(players)

        elif choice == "3":
            search_rank(players)

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main() 