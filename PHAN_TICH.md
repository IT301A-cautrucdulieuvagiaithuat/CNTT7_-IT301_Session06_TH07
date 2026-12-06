# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Ghi lượt | Chuỗi ký tự nhập vào | `Đã ghi lượt của 000999. Tổng 9 lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| Danh sách người chơi | Không nhập | Số lượng và danh sách mã theo lần xuất hiện đầu tiên | Không có |
| Số lượt của người chơi | Chuỗi mã người dùng | `<mã 6 chữ số> đã lắc <số> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| Đo so sánh | Không nhập | Bảng thời gian chạy hai giải pháp | Không có |
| Lựa chọn menu | Chuỗi nhập | Chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Chương trình khởi tạo danh sách lượt từ `make_turns()`, sau đó lặp menu. Lựa chọn 1 kiểm tra chuỗi mã rồi ghi nếu hợp lệ. Lựa chọn 2 giữ thứ tự xuất hiện đầu tiên và loại trùng lặp. Lựa chọn 3 tra cứu số lượt. Lựa chọn 4 đo thời gian hai thuật toán. Lựa chọn 5 kết thúc vòng lặp.

## 3. Hai giải pháp

### Giải pháp 1

Duyệt danh sách lượt và dùng một danh sách kết quả để kiểm tra từng mã đã xuất hiện chưa. Cách này đơn giản, không thay đổi dữ liệu đầu vào.

### Giải pháp 2

Dùng `bytearray` đánh dấu trạng thái đã xuất hiện cho mỗi mã trong miền 0..999999. Duyệt một lần lượt và thêm mã vào kết quả khi chưa được đánh dấu.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²) do tìm kiếm trong danh sách kết quả | O(n) |
| Bộ nhớ phụ (getsizeof) | O(k), k là số người chơi phân biệt | Khoảng 1 MB cho bảng đánh dấu |
| Độ dễ đọc | Rất dễ hiểu | Dễ hiểu, cần bytearray |
| Dễ bảo trì | Cao | Cao |
| Phù hợp đợt 12.12 | Chỉ phù hợp với dữ liệu nhỏ | Phù hợp dữ liệu lớn |

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 6.559 | 0.274 |
| 4.000 | 31.192 | 0.436 |
| 8.000 | 144.567 | 0.577 |

Lựa chọn và lý do: ưu tiên giải pháp 2 cho dữ liệu thực tế vì chạy tuyến tính và đáp ứng yêu cầu đo 300.000 lượt trong giới hạn 1 giây.
