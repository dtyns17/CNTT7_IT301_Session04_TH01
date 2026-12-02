# PHÂN TÍCH VÀ THIẾT KẾ – HIGHLANDS MEMBERSHIP CLI

## 1. Bối cảnh và dữ liệu

Hệ thống quản lý một danh sách `bills` gồm các số tiền nguyên (đồng), sắp theo thời gian từ hóa đơn cũ đến mới. Lịch sử mẫu là `[45000, 120000, 59000, 35000, 210000, 65000]`. Mỗi hóa đơn được `amount // 10000` điểm; tổng điểm quyết định hạng thẻ: dưới 50 là **Thành viên**, 50–99 là **Bạc**, 100–199 là **Vàng**, từ 200 là **Kim cương**. Danh sách được tạo riêng từ bản sao của dữ liệu mẫu và chỉ thay đổi sau khi thêm hóa đơn hợp lệ.

## 2. Input/Output và các trường hợp dữ liệu

| Chức năng | Input | Output hợp lệ | Bẫy và cách xử lý |
|---|---|---|---|
| 1 – Xem lịch sử và điểm | Danh sách `bills` hiện tại | Mỗi hóa đơn in một dòng `STT. <số tiền>đ`; dòng cuối `Điểm: <p> - Hạng: <hạng>`. Danh sách mẫu cho 51 điểm, hạng Bạc. | Danh sách rỗng: `Chưa có hóa đơn nào.`; hóa đơn dưới 10.000đ cộng 0 điểm, đúng 10.000đ cộng 1 điểm. |
| 2 – Thêm hóa đơn | Chuỗi nhập từ bàn phím | Khi số nguyên nằm trong [1.000, 5.000.000], thêm vào cuối lịch sử và in `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Không phải số nguyên, nhỏ hơn 1.000 hoặc lớn hơn 5.000.000: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử giữ nguyên. |
| 3 – Đếm hóa đơn lớn | Chuỗi ngưỡng nhập từ bàn phím | Đếm số tiền **lớn hơn hoặc bằng** ngưỡng; in `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương`. Danh sách rỗng: kết quả bằng 0. |
| 4 – Hóa đơn lớn nhất | Danh sách `bills` hiện tại | `Hóa đơn lớn nhất: <tiền>`; với dữ liệu mẫu là 210.000đ. | Danh sách rỗng: hàm trả về `None`, giao diện in `Chưa có hóa đơn nào.`; danh sách một phần tử trả về phần tử đó. |
| 5 – Thoát | Lựa chọn `5` | `Cảm ơn quý khách. Hẹn gặp lại!`, kết thúc vòng lặp. | Nhập sai menu (không phải các lựa chọn `1`–`5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiển thị lại menu. |

Quy tắc định dạng tiền: dấu chấm tách hàng nghìn và ký hiệu `đ` ở cuối, ví dụ `95000` thành `95.000đ`. Giá trị tích điểm chỉ dùng chia nguyên, không làm tròn lên.

## 3. Luồng chương trình

1. Khởi tạo `bills = make_bills()` để có bản sao độc lập của danh sách mẫu.
2. Lặp lại: in menu, nhận lựa chọn dạng chuỗi, bỏ khoảng trắng ở hai đầu.
3. Nếu chọn `1`: kiểm tra danh sách rỗng; nếu có dữ liệu, duyệt để in từng hóa đơn, gọi `total_points(bills)` và `tier(points)` để in tổng điểm cùng hạng.
4. Nếu chọn `2`: nhận chuỗi số tiền và gọi `add_bill(bills, amount_text)`. Hàm nghiệp vụ xác thực và chỉ `append()` khi hợp lệ. Nếu bắt được `ValueError`, in lỗi và không cập nhật; nếu thành công, gọi `total_points(bills)` rồi in xác nhận.
5. Nếu chọn `3`: nhận chuỗi ngưỡng, chuyển sang số nguyên, kiểm tra ngưỡng lớn hơn 0. Sai thì in lỗi, đúng thì gọi `count_big(bills, threshold)` và in kết quả.
6. Nếu chọn `4`: gọi `largest(bills)`; in thông báo rỗng khi kết quả là `None`, hoặc in số tiền lớn nhất.
7. Nếu chọn `5`: in lời chào rồi thoát vòng lặp. Trường hợp còn lại: in thông báo lựa chọn không hợp lệ và quay về bước 2.

Hàm nghiệp vụ chỉ nhận tham số và trả về giá trị hoặc phát sinh lỗi, không trực tiếp nhập/xuất ở màn hình. Phần `main.py` phụ trách giao tiếp với người dùng.

## 4. Phân tích ba hàm đệ quy

Mỗi lần gọi đều xử lý `bills[0]` rồi đệ quy trên `bills[1:]`, nên danh sách truyền xuống ngắn đi một phần tử. Không sử dụng `for` hay `while` bên trong ba hàm, và không sửa danh sách đầu vào.

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `total_points(bills)` | Nếu `bills` rỗng, trả về `0`. | `bills[0] // 10000 + total_points(bills[1:])` | Mỗi lần gọi giảm một phần tử, cuối cùng đến `[]`. |
| `count_big(bills, threshold)` | Nếu `bills` rỗng, trả về `0`. | Đặt `current_count` bằng 1 khi phần tử đầu `>= threshold`, ngược lại bằng 0. Trả về `current_count + count_big(bills[1:], threshold)`. | Mỗi lần gọi giảm một phần tử, cuối cùng đến `[]`. |
| `largest(bills)` | Nếu `bills` rỗng, trả về `None`. | Gọi `remaining_largest = largest(bills[1:])`, so sánh với `bills[0]`; lấy phần tử lớn hơn bằng điều kiện, không dùng `max()`. | Mỗi lần gọi giảm một phần tử, cuối cùng đến `[]`. |

### Chuỗi lời gọi của `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
```

Hình cây lời gọi:

```text
total_points([45000, 120000, 59000])
  └── 4 + total_points([120000, 59000])
              └── 12 + total_points([59000])
                           └── 5 + total_points([])
                                       └── 0
```

### Minh họa các biên

- `total_points([]) = 0`, `count_big([], 60000) = 0`, `largest([]) = None`.
- `total_points([9999]) = 0`, `total_points([10000]) = 1`.
- `count_big([60000, 59000, 65000], 60000) = 2` vì hóa đơn đúng bằng ngưỡng vẫn được tính.
- `largest([7000]) = 7000`; `largest([5, 9, 9, 1]) = 9`.
- Dữ liệu mẫu có 51 điểm; thêm hóa đơn 95.000đ (9 điểm) được 60 điểm; khi đó có 4 hóa đơn từ 60.000đ trở lên.

## 5. Khi lịch sử có 5.000 hóa đơn

Cả ba hàm đều có độ sâu đệ quy tỷ lệ với số hóa đơn, khoảng 5.001 lời gọi (tính cả trường hợp rỗng). Python thông thường có giới hạn độ sâu đệ quy mặc định khoảng 1.000 khung gọi, vì vậy lịch sử 5.000 hóa đơn nhiều khả năng gây `RecursionError: maximum recursion depth exceeded` trước khi có kết quả. Ngay cả khi nâng giới hạn thì vẫn có nguy cơ tiêu tốn nhiều bộ nhớ ngăn xếp.

Ngoài ra, cách tạo `bills[1:]` ở mỗi bước phải sao chép phần còn lại của danh sách, nên tổng thời gian và lượng dữ liệu được sao chép tăng theo bậc **O(n²)**, trong khi độ sâu ngăn xếp là **O(n)**. Đây là giải pháp phù hợp để luyện đệ quy và các bài kiểm thử 500 hóa đơn, không phải phương án lý tưởng cho danh sách rất dài. Trong hệ thống thực tế, có thể thay bằng vòng lặp để đạt thời gian **O(n)** và bộ nhớ phụ **O(1)**, hoặc sử dụng xử lý theo từng phần/lưu tổng điểm đã tính. Tuy nhiên bài này yêu cầu bắt buộc ba hàm xử lý bằng đệ quy nên giữ nguyên cách triển khai đã nêu.

## 6. Kiểm tra

Tệp `kiem_tra.py` được giữ nguyên theo bộ khởi đầu. Bảy nhóm kiểm tra: tính tổng điểm, đếm hóa đơn lớn, tìm hóa đơn lớn nhất, không sửa lịch sử, thêm hóa đơn và dữ liệu lỗi, hiệu năng trên 500 hóa đơn và luồng CLI với chuỗi nhập hợp lệ/sai.
