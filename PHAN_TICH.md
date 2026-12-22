# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `arrivals`: `list[str]` chứa giờ đến dạng `"HH:MM"` xếp theo thứ tự xuất bến | `int`: số cặp `(i, j)` với `i < j` và `arrivals[i] > arrivals[j]` | Cùng giờ: không tính (trả `0` nếu không có cặp nào lớn hơn hẳn). Đảo ngược hoàn toàn 4 chuyến: trả `6`. List rỗng `[]` hoặc 1 chuyến: trả `0`. Không sửa `arrivals`. |
| `count_overtakes_v2` | `arrivals`: `list[str]` chứa giờ đến dạng `"HH:MM"` xếp theo thứ tự xuất bến | `int`: giống `count_overtakes_v1` | Giống `count_overtakes_v1`: không tính bằng nhau, đảo ngược trả `n(n-1)/2`, list rỗng/1 chuyến trả `0`, không sửa `arrivals`. |
| `overtake_report` | `arrivals`: `list[str]` chứa giờ đến dạng `"HH:MM"` xếp theo thứ tự xuất bến | `str`: `"Số cặp chuyến vượt nhau: {k} trên {n(n-1)//2} cặp"` | `[]` → `"Không có chuyến"`. `len == 1` hoặc `k == 0` (kể cả khi có chuyến cùng giờ) → `"Không có cặp chuyến nào vượt nhau"`. 20.000 chuyến xong trong < 2 giây. Không sửa `arrivals`. |

*Lưu ý*: Chuỗi giờ định dạng `"HH:MM"` (2 chữ số giờ và 2 chữ số phút) có thứ tự từ điển trùng với thứ tự thời gian, nên có thể so sánh trực tiếp bằng `>` và `<=`.

## 2. Giải pháp 1: Duyệt vét cạn mọi cặp (Brute Force)

- **Ý tưởng**: Dùng hai vòng lặp lồng nhau duyệt qua tất cả các cặp chuyến `(i, j)` với `0 <= i < j < n`. Nếu giờ đến của chuyến `i` lớn hơn hẳn giờ đến của chuyến `j` (`arrivals[i] > arrivals[j]`) thì tăng biến đếm lên 1.
- **Minh họa** với `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`:
  - `i = 0 ("11:40")`: không lớn hơn chuyến nào phía sau → `0`.
  - `i = 1 ("12:05")`: lớn hơn `"11:55"` (j=2) và `"11:50"` (j=5) → `2`.
  - `i = 2 ("11:55")`: lớn hơn `"11:50"` (j=5) → `1`.
  - `i = 3 ("12:30")`: lớn hơn `"12:05"` (j=4) và `"11:50"` (j=5) → `2`.
  - `i = 4 ("12:05")`: lớn hơn `"11:50"` (j=5) → `1`.
  - Tổng: `0 + 2 + 1 + 2 + 1 = 6` cặp.
- **Giải thuật từng bước**:
  - B1: Lấy `n = len(arrivals)`, khởi tạo `overtake_count = 0`.
  - B2: Với `i` chạy từ `0` đến `n - 1`:
    - B3: Với `j` chạy từ `i + 1` đến `n - 1`:
      - B4: Nếu `arrivals[i] > arrivals[j]` thì `overtake_count += 1`.
  - B5: Trả về `overtake_count`.

## 3. Giải pháp 2: Chia để trị bằng Merge Sort (Đếm nghịch thế)

- **Ý tưởng**: Dựa trên thuật toán Merge Sort, chia mảng thành hai nửa trái và phải, đệ quy sắp xếp và đếm số cặp vượt nhau trong từng nửa. Khi trộn hai nửa đã sắp xếp tăng dần, mỗi khi phần tử bên phải `right[j]` nhỏ hơn hẳn phần tử bên trái `left[i]`, tất cả các phần tử từ `left[i]` đến hết nửa trái đều lớn hơn hẳn `right[j]`, nên ta cộng thêm `len(left) - i` vào kết quả mà không cần so sánh từng cặp.
- **Minh họa** với `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`:
  - Chia thành nửa trái `["11:40", "12:05", "11:55"]` (có 1 cặp vượt nhau: `(12:05, 11:55)`) và nửa phải `["12:30", "12:05", "11:50"]` (có 3 cặp vượt nhau).
  - Sau khi sắp xếp mỗi nửa: `left = ["11:40", "11:55", "12:05"]`, `right = ["11:50", "12:05", "12:30"]`.
  - Trộn hai nửa:
    - `11:40 <= 11:50` → lấy `11:40`.
    - `11:55 > 11:50` → lấy `11:50`, cộng `len(left) - 1 = 2` (vì `11:55` và `12:05` đều > `11:50`).
    - `11:55 <= 12:05` → lấy `11:55`.
    - `12:05 <= 12:05` → lấy `12:05` bên trái (không tính bằng nhau).
    - Còn lại `12:05, 12:30` bên phải → nối vào cuối.
  - Tổng: `1 + 3 + 2 = 6` cặp.
- **Giải thuật từng bước**:
  - B1: Nếu `len(arr) <= 1`, trả về `(arr, 0)`.
  - B2: Chia `arr` tại `mid = len(arr) // 2` thành `arr[:mid]` và `arr[mid:]`.
  - B3: Gọi đệ quy lấy `(left, left_count)` và `(right, right_count)`.
  - B4: Khởi tạo `merged = []`, `i = 0`, `j = 0`, `cross_count = 0`.
  - B5: Trong khi `i < len(left)` và `j < len(right)`:
    - Nếu `left[i] <= right[j]`: thêm `left[i]` vào `merged`, tăng `i`.
    - Ngược lại (`left[i] > right[j]`): thêm `right[j]` vào `merged`, `cross_count += len(left) - i`, tăng `j`.
  - B6: Nối phần còn lại của `left` hoặc `right` vào `merged`.
  - B7: Trả về `(merged, left_count + right_count + cross_count)`.

## 4. Số phép so sánh và số đo

Công thức lý thuyết:
- **Giải pháp 1**: luôn thực hiện đúng $n(n - 1) / 2$ phép so sánh.
  - $n = 1.000 \Rightarrow 499.500$ phép
  - $n = 2.000 \Rightarrow 1.999.000$ phép
  - $n = 4.000 \Rightarrow 7.998.000$ phép
- **Giải pháp 2**: xấp xỉ $n \log_2 n$ phép so sánh trong trường hợp trung bình/xấu nhất (tối đa $n \lceil \log_2 n \rceil - 2^{\lceil \log_2 n \rceil} + 1$).

Kết quả đo thực tế (dữ liệu ngẫu nhiên `random.Random(42)`, `timeit` trung bình 3 lần):

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.672 | 29,42 | 1,74 |
| 2.000 | 1.999.000 | 19.405 | 119,47 | 3,06 |
| 4.000 | 7.998.000 | 42.816 | 466,60 | 6,86 |

Phiên bản Python, máy đo: Python 3.11.9 | Windows 10 | CPU `Intel64 Family 6 Model 154 Stepping 4, GenuineIntel`.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Brute Force) | Giải pháp 2 (Merge Sort) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n \log n)$ |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(n)$ |
| Kết quả đo | Chậm tăng bậc hai (466,60 ms tại n = 4.000; ước tính > 11 giây tại n = 20.000) | Rất nhanh (6,86 ms tại n = 4.000; chỉ vài chục ms tại n = 20.000) |
| Dễ đọc, dễ bảo trì | Rất dễ đọc (6 dòng vòng lặp đơn giản) | Trung bình (cần đệ quy và hàm phụ trộn mảng) |
| Phù hợp bối cảnh | Chỉ phù hợp kiểm tra nhanh một tuyến vài chục chuyến; **không đạt** mốc 2 giây với 20.000 chuyến | Phù hợp hoàn toàn cho cả báo cáo tháng 20.000 chuyến lẫn kiểm tra nhanh một tuyến |

## 6. Lựa chọn và lý do

Chọn **Giải pháp 2 (Merge Sort – `count_overtakes_v2`)** cho hàm `overtake_report`.

**Lý do**: Theo bảng so sánh, báo cáo tháng có tới **20.000 chuyến** và yêu cầu chạy xong trong **2 giây**. Giải pháp 1 có độ phức tạp $O(n^2)$: từ 1.000 → 2.000 → 4.000 thời gian tăng gần 4 lần mỗi bước (29,42 ms → 119,47 ms → 466,60 ms), nên ở $n = 20.000$ (gấp 5 lần $n = 4.000$) thời gian dự kiến vượt quá 11 giây, chắc chắn không đạt yêu cầu. Ngược lại, Giải pháp 2 có độ phức tạp $O(n \log n)$, tại $n = 4.000$ chỉ mất 6,86 ms (nhanh hơn ~68 lần) và hoàn thành 20.000 chuyến trong thời gian rất ngắn, trong khi bộ nhớ phụ $O(n)$ với 20.000 chuỗi ngắn là hoàn toàn không đáng kể.

## 7. Chạy tay ví dụ sáu chuyến

Đầu vào: `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`

### Giải pháp 1 (các cặp được đếm)

| Chỉ số `i` | Giá trị `arrivals[i]` | Các cặp `(i, j)` với `arrivals[i] > arrivals[j]` | Số cặp |
|---|---|---|---|
| 0 | `11:40` | *(không có)* | 0 |
| 1 | `12:05` | `(1, 2)` (`12:05 > 11:55`), `(1, 5)` (`12:05 > 11:50`) | 2 |
| 2 | `11:55` | `(2, 5)` (`11:55 > 11:50`) | 1 |
| 3 | `12:30` | `(3, 4)` (`12:30 > 12:05`), `(3, 5)` (`12:30 > 11:50`) | 2 |
| 4 | `12:05` | `(4, 5)` (`12:05 > 11:50`) | 1 |
| 5 | `11:50` | *(không có)* | 0 |

**Tổng**: `0 + 2 + 1 + 2 + 1 + 0 = 6` cặp.

### Giải pháp 2 (cây chia và số cặp đếm ở mỗi lần trộn)

**Cây chia**:
- `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`
  - Trái: `["11:40", "12:05", "11:55"]`
    - `["11:40"]`
    - `["12:05", "11:55"]` → `["12:05"]`, `["11:55"]`
  - Phải: `["12:30", "12:05", "11:50"]`
    - `["12:30"]`
    - `["12:05", "11:50"]` → `["12:05"]`, `["11:50"]`

**Các bước trộn (từ lá lên gốc)**:
1. Trộn `["12:05"]` và `["11:55"]`: `12:05 > 11:55` → lấy `11:55`, đếm **+1** → `["11:55", "12:05"]`.
2. Trộn `["11:40"]` và `["11:55", "12:05"]`: `11:40 <= 11:55` → lấy `11:40`, nối phần còn lại, đếm **+0** → `["11:40", "11:55", "12:05"]`.
3. Trộn `["12:05"]` và `["11:50"]`: `12:05 > 11:50` → lấy `11:50`, đếm **+1** → `["11:50", "12:05"]`.
4. Trộn `["12:30"]` và `["11:50", "12:05"]`:
   - `12:30 > 11:50` → lấy `11:50`, đếm **+1**.
   - `12:30 > 12:05` → lấy `12:05`, đếm **+1**.
   - Nối `12:30` → `["11:50", "12:05", "12:30"]` (bước này đếm **+2**).
5. Trộn `["11:40", "11:55", "12:05"]` và `["11:50", "12:05", "12:30"]`:
   - `11:40 <= 11:50` → lấy `11:40`.
   - `11:55 > 11:50` → lấy `11:50`, đếm **+2** (`len(left) - 1 = 3 - 1 = 2`).
   - `11:55 <= 12:05` → lấy `11:55`.
   - `12:05 <= 12:05` → lấy `12:05` (bên trái, không tính bằng nhau).
   - Nối `12:05, 12:30` → `["11:40", "11:50", "11:55", "12:05", "12:05", "12:30"]` (bước này đếm **+2**).

**Tổng**: `1 + 0 + 1 + 2 + 2 = 6` cặp.
