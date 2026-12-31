"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> "17h-19h" (giờ đầu và giờ cuối của khung)."""
    return "%dh-%dh" % (start, start + k - 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    trips = make_trips()
    hours = len(trips)

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            # In số chuyến từng giờ từ 0h đến giờ cuối
            for hour, count in enumerate(trips):
                print(f"{hour}h: {count} chuyến")
            print(f"Có {hours} giờ")

        elif choice == "2":
            # Tìm khung k giờ đông chuyến nhất
            k_text = input("Số giờ của khung: ")
            try:
                k = check_window(k_text, hours)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            result = busiest(trips, k)
            if result is not None:
                start, total = result
                print(f"Đông nhất: {span(start, k)}, {total} chuyến")

        elif choice == "3":
            # Tìm khung k giờ vắng chuyến nhất
            k_text = input("Số giờ của khung: ")
            try:
                k = check_window(k_text, hours)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            result = quietest(trips, k)
            if result is not None:
                start, total = result
                print(f"Vắng nhất: {span(start, k)}, {total} chuyến")

        elif choice == "4":
            # Tính và in trung bình trượt k giờ (1 chữ số thập phân)
            k_text = input("Số giờ của khung: ")
            try:
                k = check_window(k_text, hours)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue
            averages = moving_average(trips, k)
            values_text = " ".join(f"{value:.1f}" for value in averages)
            print(f"Trung bình trượt {k} giờ ({len(averages)} khung): {values_text}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
