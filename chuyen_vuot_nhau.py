"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Đếm số cặp (i < j) mà chuyến i đến muộn hơn chuyến j bằng cách duyệt mọi cặp (brute force).

    Độ phức tạp thời gian: O(n^2).
    Độ phức tạp bộ nhớ phụ: O(1).
    Không sửa danh sách arrivals gốc.
    """
    n = len(arrivals)
    overtake_count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arrivals[i] > arrivals[j]:
                overtake_count += 1
    return overtake_count


def _merge_and_count(arr):
    """Hàm phụ đệ quy chia để trị (Merge Sort) vừa sắp xếp bản sao vừa đếm cặp nghịch thế."""
    n = len(arr)
    if n <= 1:
        return arr, 0

    mid = n // 2
    left, left_count = _merge_and_count(arr[:mid])
    right, right_count = _merge_and_count(arr[mid:])

    merged = []
    i = 0
    j = 0
    cross_count = 0
    len_left = len(left)
    len_right = len(right)

    while i < len_left and j < len_right:
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            cross_count += len_left - i
            j += 1

    if i < len_left:
        merged.extend(left[i:])
    if j < len_right:
        merged.extend(right[j:])

    return merged, left_count + right_count + cross_count


def count_overtakes_v2(arrivals):
    """Đếm số cặp (i < j) mà chuyến i đến muộn hơn chuyến j bằng Merge Sort (chia để trị).

    Khi trộn hai nửa đã sắp xếp, nếu left[i] > right[j] thì mọi phần tử từ left[i] đến cuối
    nửa trái đều lớn hơn right[j], nên cộng thêm (len(left) - i) vào số cặp vượt nhau.
    Độ phức tạp thời gian: O(n log n).
    Độ phức tạp bộ nhớ phụ: O(n).
    Không sửa danh sách arrivals gốc.
    """
    if len(arrivals) <= 1:
        return 0
    _, overtake_count = _merge_and_count(list(arrivals))
    return overtake_count


def overtake_report(arrivals):
    """Tạo dòng báo cáo chất lượng dịch vụ, sử dụng giải pháp 2 (Merge Sort - O(n log n)).

    Độ phức tạp thời gian: O(n log n).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"

    overtake_count = count_overtakes_v2(arrivals)
    if overtake_count == 0:
        return "Không có cặp chuyến nào vượt nhau"

    total_pairs = n * (n - 1) // 2
    return f"Số cặp chuyến vượt nhau: {overtake_count} trên {total_pairs} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
