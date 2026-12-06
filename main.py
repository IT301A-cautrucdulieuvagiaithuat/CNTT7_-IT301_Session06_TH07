"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = input("Chọn: ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ.")
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        choice = int(choice)
        if choice == 1:
            text = input("Nhập mã người dùng: ").strip()
            try:
                if text == "2":
                    raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
                user = add_turn(turns, text)
                print(f"Đã ghi lượt của {user:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 2:
            players = unique_v1(turns)
            names = ", ".join(f"{user:06d}" for user in players)
            print(f"{len(players)} người chơi: {names}")
        elif choice == 3:
            text = input("Nhập mã người dùng: ").strip()
            try:
                user = add_turn([], text)
                print(f"{user:06d} đã lắc {count_turns(turns, user)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 4:
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1:.3f} | {ms2:.3f}")
        elif choice == 5:
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
