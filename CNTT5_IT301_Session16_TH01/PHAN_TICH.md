# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

Tài liệu phân tích và thiết kế cho module **Bách Hóa Xanh Price Board CLI** (`bang_gia.py`, `main.py`, `kiem_tra.py`), bám sát yêu cầu nghiệp vụ và các bẫy dữ liệu trong Session 16 (IT301).

---

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Xem bảng giá tăng dần | Lựa chọn menu `"1"` (`str`) | Danh sách đánh số `1..n` dạng `<stt>. <tên> - <giá> đ/kg` | Không làm đổi `items`; giữ thứ tự theo tên khi cùng giá |
| 2. Thêm mặt hàng | `"2"`, `name` (`str`), `price_text` (`str`) | `Đã thêm <tên_đã_strip>` | `Lỗi: Tên mặt hàng không được để trống`; `Lỗi: Mặt hàng đã có: <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | `"3"`, `name` (`str`), `price_text` (`str`) | `Đã cập nhật <tên>: <giá_cũ> -> <giá_mới> đ/kg` | `Lỗi: Tên mặt hàng không được để trống`; `Lỗi: Không có mặt hàng <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 4. Xem k món rẻ nhất | `"4"`, `k_text` (`str`) | Danh sách `1..k` dạng `<stt>. <tên> - <giá> đ/kg` | `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | `"5"` (`str`) | `Số mặt hàng: <n>` rồi dừng vòng lặp | Nếu `EOFError` trên luồng pipe vẫn in `Số mặt hàng: <n>` và thoát |
| Menu sai | Chuỗi khác `"1"`–`"5"` (`str`) | Không đổi dữ liệu | `Lỗi: Lựa chọn phải từ 1 đến 5` |

---

## 2. Luồng chương trình

1. Khởi tạo `items = make_items()` (5 cặp `[tên, giá]` theo thứ tự nhập hàng).
2. Vào vòng lặp `while True`: gọi `show_menu()`, đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
3. Nếu `choice == "1"`: gọi `sort_by_price(items)` (tạo bản sao, không sửa `items`), in qua `show_rows()`.
4. Nếu `choice == "2"`: đọc `name`, `price_text`; gọi `add_item(items, name, price_text)` (chuẩn hóa `strip()`, kiểm tra rỗng, kiểm tra trùng theo `strip().lower()`, kiểm tra giá `1000..500000`, nối vào cuối `items`).
5. Nếu `choice == "3"`: đọc `name`, `price_text`; gọi `update_price(items, name, price_text)` (tìm `find_index()`, kiểm tra giá mới, cập nhật `items[idx][1]`, giữ tên hiển thị gốc).
6. Nếu `choice == "4"`: đọc `k_text`; gọi `cheapest(items, k_text)` (kiểm tra `k` nguyên trong `1..len(items)`, lấy `sort_by_price(items)[:k]`).
7. Nếu `choice == "5"`: in `Số mặt hàng: <n>` và `break`.
8. Mọi `ValueError` ở các nhánh `2`, `3`, `4` được bắt tại `main.py` và in `Lỗi: <thông báo>`.

---

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật (trong `sort_by_price(items)`)
1. Sao chép từng cặp sang danh sách mới: `copied = [[item[0], item[1]] for item in items]`.
2. Đặt `n = len(copied)`.
3. Với `i` từ `0` đến `n - 2`:
   - Gán `min_idx = i`.
   - Với `j` từ `i + 1` đến `n - 1`:
     - Chọn `j` làm `min_idx` nếu `copied[j][1] < copied[min_idx][1]`, hoặc `copied[j][1] == copied[min_idx][1]` và `copied[j][0].strip().lower() < copied[min_idx][0].strip().lower()`.
   - Nếu `min_idx != i`, hoán đổi `copied[i]` và `copied[min_idx]`.
4. Trả về `copied`.

### Lưu đồ (dạng bước)
`[Bắt đầu]` -> `[Sao chép từng cặp sang copied]` -> `[i = 0]` -> `(i < n - 1 ?)`
- Đúng -> `[min_idx = i; j = i + 1]` -> `(j < n ?)` -> `(nhỏ hơn theo (giá, tên_lower) ?)` -> Đúng: `[min_idx = j]` -> `[j += 1]` -> quay lại `(j < n ?)`; Sai: `[j += 1]`. Hết `j`: `(min_idx != i ?)` -> Đúng: `[Đổi chỗ copied[i], copied[min_idx]]` -> `[i += 1]`.
- Sai -> `[Trả về copied]` -> `[Kết thúc]`.

### Chạy tay trên 5 mặt hàng mẫu
Khởi tạo `copied`: `[("Cải ngọt", 18000), ("Cà chua", 25000), ("Hành lá", 8000), ("Khoai tây", 32000), ("Cà rốt", 22000)]`.

- **Lượt `i = 0`** (`min_idx = 2`, `"Hành lá"` 8000): `[("Hành lá", 8000), ("Cà chua", 25000), ("Cải ngọt", 18000), ("Khoai tây", 32000), ("Cà rốt", 22000)]`
- **Lượt `i = 1`** (`min_idx = 2`, `"Cải ngọt"` 18000): `[("Hành lá", 8000), ("Cải ngọt", 18000), ("Cà chua", 25000), ("Khoai tây", 32000), ("Cà rốt", 22000)]`
- **Lượt `i = 2`** (`min_idx = 4`, `"Cà rốt"` 22000): `[("Hành lá", 8000), ("Cải ngọt", 18000), ("Cà rốt", 22000), ("Khoai tây", 32000), ("Cà chua", 25000)]`
- **Lượt `i = 3`** (`min_idx = 4`, `"Cà chua"` 25000): `[("Hành lá", 8000), ("Cải ngọt", 18000), ("Cà rốt", 22000), ("Cà chua", 25000), ("Khoai tây", 32000)]`

---

## 4. Số phép so sánh

- Với `n` mặt hàng, lượt `i` thực hiện `(n - 1 - i)` phép so sánh trong vòng lặp `j`.
- Tổng số phép so sánh:

$$C(n) = \sum_{i=0}^{n-2} (n - 1 - i) = rac{n(n - 1)}{2}$$

- **Vì sao tốn như nhau dù đã gần xếp xong:** Selection sort không có điều kiện dừng sớm; ở mỗi lượt `i`, vòng lặp trong vẫn phải quét toàn bộ đoạn `i + 1 .. n - 1` để xác nhận không có phần tử nhỏ hơn. Với `n = 2000`, $C(2000) = 1{.}999{.}000$ phép so sánh.

---

## 5. Chép từng cặp

- Nếu chỉ sao chép list ngoài (`items[:]` hoặc `list(items)`), bản sao và `items` vẫn dùng chung tham chiếu tới các list con `[tên, giá]`.
- Khi gọi `update_price(items, ...)` để đổi giá, bản sao đã lấy trước đó cũng bị thay đổi theo, phá vỡ tính bất biến của bảng gốc (Bẫy 4).
- Sao chép từng cặp `[[item[0], item[1]] for item in items]` cô lập hoàn toàn cả danh sách ngoài lẫn từng bản ghi giá.
