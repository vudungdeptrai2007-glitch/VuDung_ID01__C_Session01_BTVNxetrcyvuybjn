"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def format_show(show):
    """Định dạng một dòng thông tin suất chiếu."""
    code, film, time_text, seats = show
    seat_label = "Hết vé" if seats == 0 else f"{seats} ghế trống"
    return f"{code} | {time_text} | {film} | {seat_label}"


def handle_view(shows):
    """Hiển thị menu phụ và in danh sách suất chiếu đã xếp."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    sub_choice = input("Xếp theo (1-2): ").strip()
    if sub_choice == "1":
        mode = "gio"
    elif sub_choice == "2":
        mode = "ghe"
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return

    sorted_list, passes = sort_shows(shows, mode)
    for show in sorted_list:
        print(format_show(show))
    print(f"(xếp xong sau {passes} lượt)")


def handle_add(shows):
    """Nhập thông tin và thêm một suất chiếu mới."""
    code = input("Mã suất: ")
    film = input("Tên phim: ")
    time_text = input("Giờ chiếu (HH:MM): ")
    seats_text = input("Số ghế trống: ")
    try:
        added_code = add_show(shows, code, film, time_text, seats_text)
        print(f"Đã thêm suất {added_code}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_book(shows):
    """Nhập mã suất, số vé và thực hiện đặt vé."""
    code = input("Mã suất: ")
    qty_text = input("Số vé: ")
    try:
        remaining = book(shows, code, qty_text)
        print(f"Đặt vé thành công. Còn {remaining} ghế")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            handle_view(shows)
        elif choice == "2":
            handle_add(shows)
        elif choice == "3":
            handle_book(shows)
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
