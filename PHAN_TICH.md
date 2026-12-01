# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ  | Dữ liệu (buyers, min_orders)                              | Kết quả đúng       | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2)             |
| --- | --------------------------------------------------------- | ------------------ | ----------------- | ---------- | --------------------------------------- |
| 1   | `(["KH01", "KH02", "KH01", "KH03"], 2)`                   | `["KH01"]`         | `[]`              | Sai        | `["KH01"]` / `["KH01"]`                 |
| 2   | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `[]`              | Sai        | `["KH01", "KH03"]` / `["KH01", "KH03"]` |
| 3   | `(["KH09", "KH02", "KH09", "KH02", "KH05"], 2)`           | `["KH02", "KH09"]` | `[]`              | Sai        | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 4   | `(["kh01", "KH01 ", "kh02", "KH02"], 2)`                  | `["KH01", "KH02"]` | `[]`              | Sai        | `["KH01", "KH02"]` / `["KH01", "KH02"]` |
| 5   | `([" kh10 ", "KH02", "KH10", "kh02 ", "KH01"], 2)`        | `["KH02", "KH10"]` | `[]`              | Sai        | `["KH02", "KH10"]` / `["KH02", "KH10"]` |
| 6   | `(["  kh04", "KH04 ", "kh04", "KH01"], 3)`                | `["KH04"]`         | `[]`              | Sai        | `["KH04"]` / `["KH04"]`                 |

## 2. Các lỗi tìm được

| Lỗi                          | Bộ dữ liệu làm lộ lỗi                                                                            | Dòng lệnh gây lỗi                      | Nguyên nhân                                                                                                                               |
| ---------------------------- | ------------------------------------------------------------------------------------------------ | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 1 (Sai điều kiện ngưỡng)     | Bộ 1: `(["KH01", "KH02", "KH01", "KH03"], 2)`                                                    | `if buyers.count(b) > min_orders`      | Dùng `>` thay vì `>=`, nên khách có đúng `min_orders` đơn bị loại.                                                                        |
| 2 (Không chuẩn hóa mã khách) | Bộ 2: `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` (với `min_orders=1` thấy rõ hơn) | `buyers.count(b)` và `b not in result` | Không gọi `.strip().upper()`, khiến `"KH03"` và `"kh03 "` bị coi là hai khách khác nhau, đếm thiếu và giữ nguyên chữ thường/khoảng trắng. |
| 3 (Sai thứ tự kết quả)       | Bộ 3: `(["KH09", "KH02", "KH09", "KH02", "KH05"], 2)` (với `min_orders=1` thấy rõ hơn)           | `result.append(b)` và `return result`  | Kết quả được thêm theo thứ tự xuất hiện lần đầu trong `buyers` (`KH09` trước `KH02`) thay vì xếp tăng dần theo mã khách.                  |

### Chạy tay lỗi 1

Dữ liệu nhỏ nhất: `buyers = ["KH01", "KH01"]`, `min_orders = 2`.

| Bước     | `b`      | `buyers.count(b)` | `> 2`?                | `result`                                     |
| -------- | -------- | ----------------- | --------------------- | -------------------------------------------- |
| Khởi tạo | —        | —                 | —                     | `[]`                                         |
| Lặp 1    | `"KH01"` | `2`               | `False` (`2 > 2` sai) | `[]`                                         |
| Lặp 2    | `"KH01"` | `2`               | `False` (`2 > 2` sai) | `[]`                                         |
| Kết thúc | —        | —                 | —                     | Trả về `[]` (sai, lẽ ra phải là `["KH01"]`). |

### Chạy tay lỗi 2

Dữ liệu nhỏ nhất: `buyers = ["kh01", "KH01 "]`, `min_orders = 2`.

| Bước     | `b`       | `buyers.count(b)`        | `>= 2`? | `result`                                     |
| -------- | --------- | ------------------------ | ------- | -------------------------------------------- |
| Khởi tạo | —         | —                        | —       | `[]`                                         |
| Lặp 1    | `"kh01"`  | `1` (chỉ khớp `"kh01"`)  | `False` | `[]`                                         |
| Lặp 2    | `"KH01 "` | `1` (chỉ khớp `"KH01 "`) | `False` | `[]`                                         |
| Kết thúc | —         | —                        | —       | Trả về `[]` (sai, lẽ ra phải là `["KH01"]`). |

### Chạy tay lỗi 3

Dữ liệu nhỏ nhất: `buyers = ["KH02", "KH01"]`, `min_orders = 1` (dùng `>=`).

| Bước     | `b`      | Đếm $\ge 1$? | `result`                                                                  |
| -------- | -------- | ------------ | ------------------------------------------------------------------------- |
| Khởi tạo | —        | —            | `[]`                                                                      |
| Lặp 1    | `"KH02"` | `True`       | `["KH02"]`                                                                |
| Lặp 2    | `"KH01"` | `True`       | `["KH02", "KH01"]`                                                        |
| Kết thúc | —        | —            | Trả về `["KH02", "KH01"]` (sai thứ tự, lẽ ra phải là `["KH01", "KH02"]`). |

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: vòng lặp chạy n lần, mỗi lần `count()` so sánh n phần tử $\rightarrow$ tổng cộng **n^2** lần so sánh.

Số lần so sánh của `in result`: ở lần lặp thứ i (i = 0, 1, \dots, n-1), `result` có tối đa i phần tử nên `b not in result` so sánh tối đa i lần; tổng tối đa qua n bước là `0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2` lần so sánh.

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(k), với k là số khách đủ điều kiện (trường hợp xấu nhất k = n khi mọi khách đều đạt ngưỡng, nên bộ nhớ phụ là O(n)).

Thời gian đo với 50.000 đơn: 0.0188 giây (Python 3.14, Windows 10)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ)  | Lý do                                                                                                                   |
| -------------------------------------- | --------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Vòng lặp `for b in buyers`             | Giữ (có điều chỉnh dữ liệu duyệt) | Vẫn cần duyệt qua các đơn hàng để xét điều kiện khách thân thiết.                                                       |
| `buyers.count(b) > min_orders`         | Sửa                               | Đổi `>` thành `>=` để lấy cả khách có đúng `min_orders` đơn và đếm trên mã đã chuẩn hóa `.strip().upper()`.             |
| `b not in result` và `append`          | Sửa                               | Chuẩn hóa mã trước khi kiểm tra trùng và thêm vào `result` để tránh trùng lặp do khác chữ hoa/thường hoặc khoảng trắng. |
| Giá trị trả về `result`                | Sửa                               | Sắp xếp tăng dần (`result.sort()`) trước khi trả về để kho đóng gói theo thứ tự mã.                                     |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ / sửa                     | Sai thực tế: `count()` lồng trong vòng lặp gây O(n^2) thời gian và `result` có thể chứa tới O(n) phần tử.               |

## 5. Giải pháp thứ hai

Ý tưởng: Tạo danh sách mới đã chuẩn hóa (`b.strip().upper()`), sắp xếp tăng dần bằng `sorted(...)` để các mã giống nhau nằm liền kề, sau đó quét một lượt đếm độ dài từng cụm giống nhau và thêm mã vào `result` ngay khi cụm đạt `>= min_orders`. Không dùng `set`, `dict`, `collections` và không sửa list đầu vào.

Mã giả:
Hàm loyal_customers_fast(buyers, min_orders):

    NẾU min_orders <= 0 HOẶC buyers rỗng:
        TRẢ VỀ []

    # Chuẩn hóa chữ hoa và bỏ khoảng trắng hai đầu (không sửa list đầu vào), rồi xếp tăng dần
    codes = sắp_xếp_tăng_dần([b.strip().upper() VỚI b TRONG buyers])
    result = []
    count = 1

    # Duyệt từ phần tử thứ 2 để đếm độ dài từng cụm mã giống nhau liên tiếp
    VỚI i TỪ 1 ĐẾN độ_dài(codes) - 1:
        NẾU codes[i] == codes[i - 1]:
            count = count + 1
        NGƯỢC LẠI:
            NẾU count >= min_orders:
                THÊM codes[i - 1] VÀO result
            count = 1

    # Xử lý cụm cuối cùng sau khi kết thúc vòng lặp
    NẾU count >= min_orders:
        THÊM codes[độ_dài(codes) - 1] VÀO result

    TRẢ VỀ result

| Tiêu chí                         | Mã AI đã sửa                         | Giải pháp thứ hai                    |
| -------------------------------- | ------------------------------------ | ------------------------------------ |
| Thời gian (Big-O)                | O(n^2)                               | O(n log n)                           |
| Bộ nhớ phụ (Big-O)               | O(n)                                 | O(n)                                 |
| Thời gian đo với 50.000 đơn      | `72.2036` giây                       | `0.0188` giây                        |
| Dễ đọc                           | Rất dễ đọc (gần nguyên bản AI)       | Dễ đọc, logic cụm đã sắp xếp rõ ràng |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp 100 đơn; chậm khi 50.000 đơn | Phù hợp cả 100 đơn lẫn 50.000 đơn    |

Giải pháp chọn cho báo cáo quý và lý do: Chọn **`loyal_customers_fast`** cho báo cáo quý vì gian hàng lớn có tới 50.000 đơn mỗi quý; độ phức tạp O(n log n) chạy nhanh hơn rất nhiều so với O(n^2) mà vẫn giữ mã dễ đọc, không sửa list đầu vào và không dùng cấu trúc bảng băm.
