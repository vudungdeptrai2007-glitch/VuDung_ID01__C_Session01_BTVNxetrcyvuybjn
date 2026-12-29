"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    is_valid_format = (
        len(time_text) == 5
        and time_text[2] == ":"
        and time_text[:2].isascii()
        and time_text[:2].isdigit()
        and time_text[3:].isascii()
        and time_text[3:].isdigit()
    )
    if not is_valid_format:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code_key = code.strip().upper()
    for show in shows:
        if show[0].strip().upper() == code_key:
            return show
    raise ValueError(f"Không có suất {code_key}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_key = code.strip().upper()
    if not code_key or any(show[0].strip().upper() == code_key for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code_key}")

    film_name = film.strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    valid_time = check_time(time_text)

    seat_str = str(seats_text).strip()
    if not (seat_str.isascii() and seat_str.isdigit()):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seat_str)
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code_key, film_name, valid_time, seats])
    return code_key


def comes_before(show_a, show_b, mode):
    """Trả về True nếu show_a phải đứng trước show_b theo chế độ xếp mode."""
    if mode == "gio":
        return (show_a[2], show_a[0].upper()) < (show_b[2], show_b[0].upper())
    if mode == "ghe":
        return (-show_a[3], show_a[0].upper()) < (-show_b[3], show_b[0].upper())
    raise ValueError(f"Chế độ xếp không hợp lệ: {mode}")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError(f"Chế độ xếp không hợp lệ: {mode}")

    # Sao chép sâu từng suất để không làm thay đổi lịch gốc
    result = [show[:] for show in shows]
    count = len(result)
    passes = 0

    for i in range(count - 1):
        swapped = False
        passes += 1
        for j in range(count - 1 - i):
            if comes_before(result[j + 1], result[j], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    qty_str = str(qty_text).strip()
    if not (qty_str.isascii() and qty_str.isdigit()):
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_str)
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
