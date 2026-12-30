# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch theo tiêu chí |number |In danh sách suất chiếu theo tiêu chí đã chọn |Lỗi: Tiêu chí phải là 1, 2 hoặc 3 nếu nhập ngoài 1, 2, 3 |
| Đặt vé |str |Đã đặt vé suất S05, còn 0 ghế (ví dụ) |Lỗi: Không có suất S99; Lỗi: Suất S04 đã hết vé; Lỗi: Số vé phải từ 1 đến 42 |
| Xem suất còn vé|không có |In các suất có số ghế trống lớn hơn 0 theo tiêu chí 1 |Nếu không còn suất nào thì danh sách kết quả rỗng |
|Thoát |không có |Thoát |báo lỗi nhập không hợp lệ |

## 2. Luồng chương trình
LẶP:
    Hiển thị menu chính:
        1. Xem lịch theo tiêu chí
        2. Đặt vé
        3. Xem suất còn vé
        4. Thoát

 Nhập chức năng

    NẾU chức năng = 1:
        Hiển thị menu tiêu chí:
            1. Theo giờ chiếu
            2. Nhiều ghế trống nhất
            3. Theo tên phim

        Nhập tiêu chí

        NẾU tiêu chí không thuộc 1, 2, 3:
            In lỗi
        NGƯỢC LẠI:
            Gọi sort_shows()
            In danh sách suất chiếu

    NẾU chức năng = 2:
        Nhập mã suất
        Nhập số vé
        Gọi hàm đặt vé

        NẾU mã suất không tồn tại:
            In lỗi
        NẾU suất đã hết vé:
            In lỗi
        NẾU số vé không hợp lệ:
            In lỗi
        NGƯỢC LẠI:
            Cập nhật số ghế trống
            In thông báo đặt vé thành công

    NẾU chức năng = 3:
        Lọc các suất có ghế trống > 0
        Sắp xếp theo tiêu chí 1
        In danh sách

    NẾU chức năng = 4:
        Thoát chương trình

    NẾU chức năng không hợp lệ:
        In lỗi và quay lại menu chính

KẾT THÚC
## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2
Quy tắc so sánh tuple trong Python
Python so sánh hai tuple từ trái sang phải theo từng phần tử: gặp cặp khác nhau đầu tiên thì quyết định thứ tự, chỉ khi bằng nhau mới xét tiếp phần tử sau.

Khóa tuple cho từng tiêu chí (1 lần sorted, không reverse=True)
Tiêu chí 1 (giờ tăng, cùng giờ phòng tăng): (gio, phong)

Tiêu chí 2 (ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng): (-ghe_trong, gio, phong)

Tiêu chí 3 (tên phim A-Z, cùng phim giờ tăng): (phim, gio)
## 4. Vì sao reverse=True sai
Khi dùng khóa (ghe_trong, gio, phong) với reverse=True, Python đảo chiều toàn bộ tuple, không chỉ riêng ghe_trong:

Ở nhóm cùng 42 ghế (S03 09:15 P2, S06 19:30 P1, S01 19:30 P3), gio và phong cũng bị đảo ngược.

Kết quả sai trong nhóm 42 ghế sẽ thành: S01 (19:30 P3) → S06 (19:30 P1) → S03 (09:15 P2) — giờ muộn lên trước giờ sớm và phòng lớn lên trước phòng nhỏ.
## 5. Big-O, sorted và list.sort()
 độ phức tạp :Thời gian: O(n log n)
Không gian phụ: O(n) cho danh sách mới và mảng khóa tạm của sorted

sorted() tạo và trả về một list mới, giữ nguyên shows (đáp ứng Bẫy 3).

list.sort() sắp xếp tại chỗ (in-place) trên list gốc và trả về None theo quy ước của Python để nhấn mạnh rằng thao tác này làm thay đổi dữ liệu gốc.