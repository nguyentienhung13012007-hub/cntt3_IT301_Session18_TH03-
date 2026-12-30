"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    # Chuẩn hóa chuỗi nhập trước khi kiểm tra
    criterion = text.strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    key_type = check_criterion(criterion)

    if key_type == "1":
        # Giờ tăng -> phòng tăng
        return sorted(shows, key=lambda show: (show[2], show[3]))
    if key_type == "2":
        # Ghế trống giảm (đảo dấu) -> giờ tăng -> phòng tăng
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))
    # Tên phim A-Z -> giờ tăng
    return sorted(shows, key=lambda show: (show[1], show[2]))


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    normalized_code = code.strip().upper()
    for show in shows:
        if show[0].upper() == normalized_code:
            return show
    raise ValueError(f"Không có suất {normalized_code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    code_upper, _, _, _, seats_left = show

    # Kiểm tra suất đã hết vé trước khi parse số lượng đặt
    if seats_left <= 0:
        raise ValueError(f"Suất {code_upper} đã hết vé")

    try:
        seats_to_book = int(seats_text.strip())
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"Số vé phải từ 1 đến {seats_left}") from exc

    if seats_to_book < 1 or seats_to_book > seats_left:
        raise ValueError(f"Số vé phải từ 1 đến {seats_left}")

    show[4] = seats_left - seats_to_book
    return show[0], show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    open_shows = [show for show in shows if show[4] > 0]
    return sort_shows(open_shows, "1")