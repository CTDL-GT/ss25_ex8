# Phân tích `check_input`

## Các lỗi trong mã cũ

- Với `ai_cheapest` và `([30, 10, 20], 2)`, `before = list(args)` tạo một **list mới** chứa các phần tử của tuple `args`. `before[0]` và `args[0]` vẫn là cùng một danh sách. Sau `prices.sort()`, cả hai đều là `[10, 20, 30]`.
- Vì `old` và `new` cùng trỏ tới danh sách đó, khi danh sách bị sửa thì cả hai cùng đổi; phép so sánh `old != new` là `False`. Cần chụp riêng từng giá trị: với list dùng `list(value)`, với dict dùng `dict(value)`, còn kiểu khác giữ nguyên.
- `return "giữ nguyên dữ liệu"` nằm bên trong vòng `for`, sau nhánh `if`. Vì thế, nếu tham số đầu tiên không đổi, hàm trả về ngay và không kiểm tra tham số kế tiếp. Đặt lệnh trả về này sau vòng lặp.
- `enumerate` mặc định đếm từ 0, trong khi yêu cầu đếm tham số từ 1. Dùng `enumerate(..., start=1)`.
- `ai_first([])` ném `IndexError`; mã cũ không bắt ngoại lệ nên lỗi thoát khỏi `check_input` và chương trình dừng. Bản sửa bắt lỗi, vẫn so sánh các tham số, rồi gắn tên loại lỗi vào kết quả. Trường hợp này trả `giữ nguyên dữ liệu (hàm báo IndexError)`.
- Một hàm vừa sửa dữ liệu vừa báo lỗi sẽ được báo là đã sửa tham số đầu tiên thay đổi, kèm hậu tố lỗi. Ví dụ hàm thêm `9` vào list rồi ném `ValueError` trả `sửa tham số thứ 1: [1] → [1, 9] (hàm báo ValueError)`.

## Tác dụng phụ của các hàm AI

- `ai_cheapest` sửa list `prices` bằng `sort()`. Có thể viết kết quả không sửa dữ liệu đầu vào bằng `return sorted(prices)[:k]`.
- `ai_merge` nối `night_orders` vào `day_orders`. Có thể viết `return day_orders + night_orders`.
- `ai_restock` ghi khóa vào dict `stock`. Có thể viết `return {**stock, code: stock.get(code, 0) + quantity}`.
- `ai_first` chỉ đọc phần tử, không sửa dữ liệu đầu vào.

`ai_merge([101, 102], [])` không làm list thay đổi vì vòng lặp không có lượt nào. Hàm có khả năng gây tác dụng phụ, nhưng bộ dữ liệu này không kích hoạt thay đổi; cần chọn dữ liệu biên có ít nhất một đơn ca đêm để phát hiện.

## Năm bộ thử bổ sung

Các ca dưới đây chạy với phiên bản đã sửa. `MUTATE` là hàm cục bộ trong kiểm thử: nó chỉ được dùng để tạo tình huống cần phát hiện.

| Trường hợp | Lời gọi | Kết quả mong đợi | Kết quả chạy |
|---|---|---|---|
| Sửa tham số thứ hai | `check_input(second, ([1], [2]))`, trong đó `second(a, b): b.append(3)` | `sửa tham số thứ 2: [2] → [2, 3]` | `sửa tham số thứ 2: [2] → [2, 3]` |
| Sửa cả hai tham số | `check_input(both, ([1], [2]))`, trong đó `both(a, b): a.append(3); b.append(4)` | `sửa tham số thứ 1: [1] → [1, 3]` | `sửa tham số thứ 1: [1] → [1, 3]` |
| Tham số không phải list | `check_input(add, (2,))`, trong đó `add(n): return n + 1` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |
| Không có tham số | `check_input(no_args, ())`, trong đó `no_args(): return None` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |
| Sửa rồi trả lại như cũ | `check_input(restore, ([1],))`, trong đó `restore(a): a.append(2); a.pop()` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |

Kết quả của ca “sửa cả hai” là tham số thứ nhất vì công cụ trả thay đổi đầu tiên theo thứ tự, sau khi đã gọi hàm và có thể so sánh đủ các tham số.
