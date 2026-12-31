# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Chọn `1` (`str`) | Từng dòng `<giờ>h: <số> chuyến` (từ `0h` đến `23h`), cuối cùng `Có <n> giờ` | Bẫy 4: không làm thay đổi list `trips` gốc |
| 2. Khung giờ đông nhất | Chọn `2` (`str`), nhập `k` (`str`, chuyển `int` từ `1` đến `n`) | `Đông nhất: <s>h-<s + k - 1>h, <tổng> chuyến` | Bẫy 1 (`k = 1`, giờ 8 và giờ 18 cùng 510 chuyến): chọn khung sớm nhất `8h-8h`; Bẫy 2 (`k = 1` cho 24 khung, `k = 24` cho 1 khung `0h-23h`); Bẫy 3 (`0`, `25`, chữ): `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` (hàm nghiệp vụ trả `None` nếu `k` sai); Bẫy 5 (300.000 giờ, khung 100.000 giờ): dùng cửa sổ trượt chạy trong 2 giây |
| 3. Khung giờ vắng nhất | Chọn `3` (`str`), nhập `k` (`str`, chuyển `int` từ `1` đến `n`) | `Vắng nhất: <s>h-<s + k - 1>h, <tổng> chuyến` | Bẫy 1: bằng nhau chọn khung sớm nhất; Bẫy 2 (`k = 24` ra `0h-23h`); Bẫy 3 (`0`, `25`, chữ): `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` (hàm nghiệp vụ trả `None` nếu `k` sai) |
| 4. Trung bình trượt | Chọn `4` (`str`), nhập `k` (`str`, chuyển `int` từ `1` đến `n`) | `Trung bình trượt <k> giờ (<m> khung): <các giá trị 1 chữ số thập phân cách nhau 1 dấu cách>` | Bẫy 2 (`k = 1` ra 24 giá trị, `k = 24` ra 1 giá trị); Bẫy 3 (`k` sai): `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` (hàm `moving_average` trả `[]` nếu `k` sai) |
| 5. Thoát | Chọn `5` (`str`) | `Tạm biệt!` rồi kết thúc chương trình | Không có lỗi |
| Chọn menu sai | Chuỗi khác `1-5` (`str`) | Không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu |

## 2. Luồng chương trình

Chương trình tách làm hai tệp: `chuyen_theo_gio.py` chứa các hàm xử lý dữ liệu (không gọi `input()`, `print()`) và `main.py` chạy vòng lặp menu dòng lệnh.

Các bước chạy của `main()`:

1. Khởi tạo dữ liệu mẫu `trips = make_trips()` (24 giờ, từ giờ `0` đến giờ `23`) và `hours = len(trips)`.
2. Lặp `while True`:
   - Gọi `show_menu()` để in menu 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: duyệt `trips` in `<giờ>h: <số> chuyến` cho từng giờ và cuối cùng in `Có <n> giờ`.
   - Nếu `choice == "2"`: đọc số giờ của khung `k_text`, kiểm tra bằng `check_window(k_text, hours)` (lỗi `ValueError` thì in `Lỗi: <thông báo>`), gọi `busiest(trips, k)` và in `Đông nhất: <khung>, <tổng> chuyến` (khung định dạng bằng `span(start, k)`).
   - Nếu `choice == "3"`: đọc `k_text`, kiểm tra bằng `check_window`, gọi `quietest(trips, k)` và in `Vắng nhất: <khung>, <tổng> chuyến`.
   - Nếu `choice == "4"`: đọc `k_text`, kiểm tra bằng `check_window`, gọi `moving_average(trips, k)` và in `Trung bình trượt <k> giờ (<m> khung): <các giá trị 1 chữ số thập phân>`.
   - Nếu `choice == "5"`: in `Tạm biệt!` rồi `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

### Các bước của `window_sums(trips, k)`

- **B1:** Nếu `k <= 0` hoặc `k > len(trips)` thì trả về `[]` và dừng.
- **B2:** Tính tổng khung đầu tiên gồm `k` giờ đầu (`0` đến `k - 1`): `total = sum(trips[:k])`, khởi tạo `sums = [total]`.
- **B3:** Khởi tạo `i = k`.
- **B4:** Nếu `i >= len(trips)` thì trả về `sums` và dừng.
- **B5:** Cập nhật tổng mới bằng cách cộng giờ vừa vào khung và trừ giờ vừa ra khỏi khung: `total = total + trips[i] - trips[i - k]`. Ghi `total` vào cuối `sums`.
- **B6:** Tăng `i = i + 1` và quay lại **B4**.

### Lưu đồ

```text
[Bắt đầu]
    |
    v
< k <= 0 hoặc k > len(trips) ? > ---(Đúng)---> [Trả về []] ---> [Kết thúc]
    |
  (Sai)
    v
total = sum(trips[:k])
sums = [total]
i = k
    |
    v
< i < len(trips) ? > ---(Sai)---> [Trả về sums] ---> [Kết thúc]
    |
  (Đúng)
    v
total = total + trips[i] - trips[i - k]
sums.append(total)
i = i + 1
    |
    +--- (Quay lại kiểm tra i < len(trips))
```

### Bảng chạy tay `window_sums(trips, 3)` cho năm khung đầu

Dữ liệu đầu ngày: `0h: 40`, `1h: 25`, `2h: 15`, `3h: 10`, `4h: 20`, `5h: 60`, `6h: 180`.

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | Khung đầu (`0h: 40`, `1h: 25`, `2h: 15`) | Không có | `40 + 25 + 15 = 80` |
| 1h-3h | `3h` (`10`) | `0h` (`40`) | `80 + 10 - 40 = 50` |
| 2h-4h | `4h` (`20`) | `1h` (`25`) | `50 + 20 - 25 = 45` |
| 3h-5h | `5h` (`60`) | `2h` (`15`) | `45 + 60 - 15 = 90` |
| 4h-6h | `6h` (`180`) | `3h` (`10`) | `90 + 180 - 10 = 260` |

## 4. Số khung; dấu so sánh trong busiest

### Số khung khi có `n` giờ và khung `k` giờ

- Khi `1 <= k <= n`: giờ bắt đầu `s` của một khung dài `k` giờ phải thỏa `0 <= s` và `s + k - 1 <= n - 1` (tức `0 <= s <= n - k`). Do đó có đúng **`n - k + 1`** khung (ví dụ với `n = 24`: `k = 1` có `24` khung, `k = 24` có `1` khung là `0h-23h`).
- Khi `k > n`: mỗi khung cần đủ `k` giờ liên tiếp trong khi dữ liệu chỉ có `n` giờ ít hơn `k`, nên không tồn tại giờ bắt đầu `s >= 0` nào để ghép đủ một khung (`n - k < 0`). Vì vậy không có khung nào (`0` khung) và `window_sums` trả về `[]`.

### Dấu so sánh trong `busiest`

Trong `busiest`, khi duyệt `sums` từ trái sang phải (từ khung sớm nhất đến khung muộn nhất), phải dùng dấu **`>`** (`if sums[start] > best_total:`), **không dùng `>=`**:

- Chỉ cập nhật `best_start` và `best_total` khi khung sau có tổng **lớn hơn hẳn** tổng lớn nhất đang giữ. Nếu bằng nhau thì bỏ qua, giữ nguyên khung đã gặp trước đó (khung sớm hơn).
- Ví dụ với `k = 1` trên dữ liệu mẫu:
  - Đến giờ `8` (`8h-8h`), tổng là `510`, lớn hơn các giờ trước nên cập nhật `best_start = 8`, `best_total = 510`.
  - Đến giờ `18` (`18h-18h`), tổng cũng là `510`. Vì dùng dấu `>`, phép so `510 > 510` sai nên giữ nguyên `best_start = 8` (`8h-8h`). Nếu dùng `>=` thì `510 >= 510` đúng và sẽ ghi đè sai thành `18h-18h`.

(Tương tự, trong `quietest` dùng dấu `<` để giữ khung sớm nhất khi nhiều khung cùng vắng nhất.)

## 5. Số phép cộng và Big-O

Với `n = 300.000` giờ và `k = 100.000` giờ, số khung là `n - k + 1 = 200.001` khung:

- **Bản cũ (cộng lại từng khung):**
  - Mỗi khung phải cộng `100.000` số (khoảng `100.000` phép cộng, chính xác là `99.999`).
  - Tổng số phép cộng cho `200.001` khung: `200.001 * 100.000 ≈ 20.000.100.000` (khoảng **20 tỷ phép cộng**).
  - Độ phức tạp thời gian: `O((n - k + 1) * k)` (thường viết `O(n * k)`, trường hợp xấu nhất khi `k ≈ n / 2` là `O(n^2)`).
  - Bộ nhớ phụ: `O(n - k + 1)` để lưu danh sách tổng các khung (tối đa `O(n)`).
- **Bản mới (cửa sổ trượt):**
  - Tính tổng khung đầu tiên (`sum(trips[:100000])`): khoảng `100.000` phép cộng.
  - Trượt qua `200.000` khung còn lại: mỗi bước thực hiện `1` phép cộng và `1` phép trừ -> `200.000` phép cộng và `200.000` phép trừ.
  - Tổng cộng khoảng **300.000 phép cộng** (và `200.000` phép trừ, tổng `500.000` phép cộng/trừ), ít hơn bản cũ hàng chục nghìn lần.
  - Độ phức tạp thời gian: `O(n)` (duyệt qua `trips` đúng một lượt, không phụ thuộc `k`; các hàm `busiest`, `quietest`, `moving_average` cũng là `O(n)`).
  - Bộ nhớ phụ: `O(n - k + 1)` để lưu list kết quả `sums` (tối đa `O(n)`).
