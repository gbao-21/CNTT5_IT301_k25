"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = [b.strip().upper() for b in buyers if isinstance(b, str) and b.strip()]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    normalized = [
        buyer.strip().upper()
        for buyer in buyers
        if isinstance(buyer, str) and buyer.strip()
    ]
    normalized.sort()

    result = []
    i = 0
    while i < len(normalized):
        code = normalized[i]
        j = i + 1
        while j < len(normalized) and normalized[j] == code:
            j += 1
        if j - i >= min_orders:
            result.append(code)
        i = j
    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
