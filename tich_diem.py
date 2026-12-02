"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm tích lũy, tính bằng đệ quy theo từng hóa đơn."""
    if not bills:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm số hóa đơn đạt hoặc vượt ngưỡng bằng đệ quy."""
    if not bills:
        return 0
    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy, không sử dụng max()."""
    if not bills:
        return None
    remaining_largest = largest(bills[1:])
    if remaining_largest is None or bills[0] > remaining_largest:
        return bills[0]
    return remaining_largest


def add_bill(bills, amount_text):
    """Kiểm tra số tiền hợp lệ rồi thêm hóa đơn vào cuối lịch sử."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        amount = int(amount_text.strip())
    except (ValueError, TypeError, AttributeError):
        raise ValueError(error_message) from None
    if not 1000 <= amount <= 5000000:
        raise ValueError(error_message)
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
