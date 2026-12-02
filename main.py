"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị hóa đơn theo thứ tự và tổng điểm, hạng thành viên."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Nhập ngưỡng hợp lệ rồi đếm hóa đơn từ ngưỡng trở lên."""
    threshold_text = input("Ngưỡng (đồng): ")
    try:
        threshold = int(threshold_text.strip())
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    if threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Điều phối menu liên tục; lỗi nhập không kết thúc chương trình."""
    bills = make_bills()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            try:
                amount_text = input("Số tiền hóa đơn (đồng): ")
            except EOFError:
                break
            try:
                amount = add_bill(bills, amount_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            biggest_bill = largest(bills)
            if biggest_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(biggest_bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
