"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def show_criteria_menu():
    """In menu phụ chọn tiêu chí sắp xếp."""
    print("1. Theo giờ chiếu")
    print("2. Nhiều ghế trống nhất")
    print("3. Theo tên phim")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_criteria_menu()
            criterion = input("Chọn tiêu chí (1-3): ")
            try:
                # Không sửa shows; sort_shows trả list mới
                sorted_shows = sort_shows(shows, criterion)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
                continue
            show_rows(sorted_shows)

        elif choice == "2":
            code = input("Mã suất: ")
            seats_text = input("Số vé: ")
            try:
                booked_code, seats_left = book(shows, code, seats_text)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
                continue
            print(f"Đã đặt vé suất {booked_code}, còn {seats_left} ghế")

        elif choice == "3":
            open_shows = still_open(shows)
            show_rows(open_shows)

        elif choice == "4":
            break

        else:
            print("Lỗi: Chức năng phải là 1, 2, 3 hoặc 4")


if __name__ == "__main__":
    main()