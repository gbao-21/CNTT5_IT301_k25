"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    clean_text = text.strip().upper()
    if len(clean_text) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_part = clean_text[:-1]
    letter = clean_text[-1]
    if not (row_part.isascii() and row_part.isdigit()) or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_part)
    if not (1 <= row <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    target = name.strip().lower()
    for rank, group_name in enumerate(GROUPS):
        if group_name.lower() == target:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = ticket.strip().upper()
    if not (len(clean_ticket) == 6 and clean_ticket[:2] == "VJ"
            and clean_ticket[2:].isascii() and clean_ticket[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    rank = group_rank(group)
    canonical_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    canonical_seat = f"{row}{letter}"
    for passenger in passengers:
        if passenger[2] == canonical_seat:
            raise ValueError(f"Ghế {canonical_seat} đã có người")

    passengers.append([clean_ticket, canonical_group, canonical_seat])
    return clean_ticket


def _boarding_key(passenger):
    """Khóa 3 tiêu chí: (hạng nhóm tăng, -hàng ghế để hàng lớn trước, chữ ghế tăng)."""
    row, letter = parse_seat(passenger[2])
    return group_rank(passenger[1]), -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    copied = [p[:] for p in passengers]
    for i in range(1, len(copied)):
        current = copied[i]
        current_key = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(copied[j]) > current_key:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    clean_k = k_text.strip()
    if not (clean_k.isascii() and clean_k.isdigit()):
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    k = int(clean_k)
    if not (1 <= k <= total):
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    ordered = boarding_order(passengers)
    invited = [p[0] for p in ordered[:k]]
    invited_set = set(invited)
    passengers[:] = [p for p in passengers if p[0] not in invited_set]
    return invited
