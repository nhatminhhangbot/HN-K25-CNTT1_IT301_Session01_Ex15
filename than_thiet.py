"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""

import time


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Duyệt từng đơn, đếm số đơn của khách đó, thêm vào kết quả nếu đủ điều kiện.
    # Độ phức tạp: O(n), bộ nhớ phụ O(1).
    if min_orders <= 0 or not buyers:
        return []

    normalized_buyers = [b.strip().upper() for b in buyers]
    result = []
    for code in normalized_buyers:
        if normalized_buyers.count(code) >= min_orders and code not in result:
            result.append(code)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai: chuẩn hóa -> sắp xếp -> đếm cụm liên tiếp."""
    if min_orders <= 0 or not buyers:
        return []

    sorted_codes = sorted(b.strip().upper() for b in buyers)
    result = []
    count = 1

    for i in range(1, len(sorted_codes)):
        if sorted_codes[i] == sorted_codes[i - 1]:
            count += 1
        else:
            if count >= min_orders:
                result.append(sorted_codes[i - 1])
            count = 1

    if count >= min_orders:
        result.append(sorted_codes[-1])

    return result


def _run_test_suite():
    test_cases = [
        ("Bộ 1 - Đúng ngưỡng min_orders", ["KH01", "KH02", "KH01", "KH03"], 2),
        ("Bộ 2 - Viết thường & thừa khoảng trắng",
         ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        ("Bộ 3 - Thứ tự đặt không theo mã KH",
         ["KH09", "KH02", "KH09", "KH02", "KH05"], 2),
        ("Bộ 4 - Vừa sai ngưỡng vừa viết thường/khoảng trắng",
         ["kh01", "KH01 ", "kh02", "KH02"], 2),
        ("Bộ 5 - Nhiều khách đạt, thứ tự lộn xộn & có khoảng trắng",
         [" kh10 ", "KH02", "KH10", "kh02 ", "KH01"], 2),
        ("Bộ 6 - Một khách nhiều đơn có khoảng trắng",
         ["  kh04", "KH04 ", "kh04", "KH01"], 3),
    ]

    for label, buyers, min_orders in test_cases:
        snapshot = list(buyers)
        res_fast = loyal_customers_fast(buyers, min_orders)
        assert buyers == snapshot, f"List đầu vào bị sửa ở {label}"
        print(f"{label}: buyers={buyers}, min_orders={min_orders} -> fast={res_fast}")


if __name__ == "__main__":
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:",
          loyal_customers(buyers, min_orders))

    print("\n--- Chạy 6 bộ dữ liệu kiểm chứng ---")
    _run_test_suite()

    # Đo hiệu năng với 50.000 đơn của 25.000 khách (mỗi khách xuất hiện 2 lần, xen kẽ)
    large_buyers = [f"KH{(i % 25000) + 1:05d}" for i in range(50000)]
    t0 = time.perf_counter()
    out_fast = loyal_customers_fast(large_buyers, 2)
    t1 = time.perf_counter()
    print(
        f"\n50.000 đơn - loyal_customers_fast: {t1 - t0:.4f}s (số khách đạt: {len(out_fast)})")
