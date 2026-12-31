"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    c = text.strip()
    if c not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return c


def sort_shows(shows, criterion):
    c = check_criterion(criterion)
    if c == "1":
        return sorted(shows, key=lambda s: (s[2], s[3]))
    if c == "2":
        return sorted(shows, key=lambda s: (-s[4], s[2], s[3]))
    return sorted(shows, key=lambda s: (s[1], s[2]))


def find_show(shows, code):
    key = code.strip().upper()
    for show in shows:
        if show[0].upper() == key:
            return show
    raise ValueError(f"Không có suất {key}")


def book(shows, code, seats_text):
    show = find_show(shows, code)
    if show[4] == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")
    t = seats_text.strip()
    if not t.isdigit():
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")
    n = int(t)
    if n < 1 or n > show[4]:
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")
    show[4] -= n
    return (show[0], show[4])


def still_open(shows):
    return sort_shows([s for s in shows if s[4] > 0], "1")