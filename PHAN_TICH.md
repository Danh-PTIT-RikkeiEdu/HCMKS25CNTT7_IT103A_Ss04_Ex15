# Phản biện mã do AI viết: thống kê chi tiêu theo nhóm lồng nhau

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu | Hàm | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa |
|---|---|---|---|---|---|---|
| 1 | [100000, -30000] | total_spending | 70000 | 100000 | Sai | 70000 |
| 2 | [120000, [45000, -45000]] | total_spending | 120000 | 165000 | Sai | 120000 |
| 3 | [120000, [45000, 30000]] | count_transactions | 3 | 4 | Sai | 3 |
| 4 | [120000, []] | count_transactions | 1 | 2 | Sai | 1 |
| 5 | [[[30000]], [45000]] | deepest_level | 3 | 2 | Sai | 3 |
| 6 | Danh sách lồng 5000 cấp chứa [50000] | total_spending | 50000 | RecursionError | Sai | 50000 (bằng total_spending_loop) |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | [100000, -30000] | elif item > 0: | Chỉ cộng số dương, bỏ qua số âm hoàn tiền |
| 2 | [120000, []] | count += 1 + count_transactions(item) | Cộng thêm 1 cho mỗi nhóm con nên đếm nhầm cả nhóm thành giao dịch |
| 3 | [[[30000]], [45000]] | deepest = deepest_level(item) + 1 | Gán đè giá trị độ sâu bằng nhóm đứng sau thay vì lấy giá trị lớn nhất |

### Chạy tay lỗi 1

Dữ liệu [100000, -30000]:
- total = 0
- Gặp 100000 > 0 nên total = 100000
- Gặp -30000 không thỏa item > 0 nên bỏ qua, trả về 100000 (sai, đúng là 70000).

### Chạy tay lỗi 2

Dữ liệu [120000, []]:
- count = 0
- Gặp 120000 nên count = 1
- Gặp [] là list nên count = 1 + 1 + count_transactions([]) = 2 + 0 = 2 (sai, đúng là 1).

### Chạy tay lỗi 3

Dữ liệu [[[30000]], [45000]]:
- deepest = 1
- Gặp [[30000]] có độ sâu 2 nên deepest = 2 + 1 = 3
- Gặp [45000] có độ sâu 1 nên gán đè deepest = 1 + 1 = 2, trả về 2 (sai, đúng là 3).

### Ba câu hỏi kiểm tra cho hàm chứa lỗi

- Trường hợp cơ sở: danh sách rỗng hoặc chỉ chứa số nguyên không có list con (không gọi đệ quy nữa).
- Phần ghép: total_spending cộng kết quả con, count_transactions cộng số giao dịch con, deepest_level lấy giá trị lớn nhất giữa độ sâu hiện tại và độ sâu con + 1.
- Tiến về cơ sở: mỗi lần gọi đệ quy đi vào danh sách con bên trong nên độ sâu lồng giảm đi 1 cho tới khi hết list con.

## 3. Độ sâu call stack

Dữ liệu lồng d cấp cần d tầng. Báo RecursionError từ khoảng 1000 cấp (Python 3.15.2, MSI GF65).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Cách nhận biết nhóm con type(item) == list | Giữ | Phân biệt đúng số tiền và danh sách nhóm con |
| elif item > 0 trong total_spending | Sửa | Đổi thành else để trừ cả các giao dịch hoàn tiền âm |
| count += 1 + count_transactions(item) | Sửa | Bỏ số 1 để không đếm nhóm làm giao dịch |
| deepest = deepest_level(item) + 1 | Sửa | Chỉ cập nhật nếu độ sâu mới lớn hơn deepest hiện tại |
| Lời giải thích xử lý được mọi độ sâu | Loại bỏ | Sai vì Python giới hạn độ sâu đệ quy khoảng 1000 tầng |

## 5. Giải pháp thứ hai

Ý tưởng: Dùng một danh sách làm ngăn xếp (stack) chứa danh sách cần duyệt. Lấy từng danh sách ra, gặp số thì cộng vào tổng, gặp nhóm con thì đưa tiếp vào stack cho tới khi stack rỗng.

Mã giả:

    HÀM total_spending_loop(items):
        total = 0
        stack = [items]
        TRONG KHI stack còn phần tử:
            current = stack.pop()
            VỚI MỖI item TRONG current:
                NẾU item là list: thêm item vào stack
                NGƯỢC LẠI: total = total + item
        TRẢ VỀ total

| Tiêu chí | total_spending (đệ quy, đã sửa) | total_spending_loop |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ phụ (Big-O) | O(d) với d là độ sâu lồng | O(d) (hoặc tối đa số nhóm chờ duyệt) |
| Độ sâu dữ liệu chịu được | Khoảng dưới 1000 cấp | Chịu được 5000 cấp hoặc hơn |
| Dễ đọc | Ngắn gọn, dễ nhìn | Dễ hiểu với vòng lặp và stack |
| Phù hợp với dữ liệu thường / dữ liệu lỗi | Tốt cho dữ liệu 2-3 cấp, lỗi nếu 5000 cấp | Chạy ổn cho cả dữ liệu thường lẫn dữ liệu lỗi 5000 cấp |

Giải pháp chọn cho màn hình và lý do: Chọn total_spending_loop vì thời gian vẫn là O(n) nhưng không bị lỗi RecursionError khi gặp dữ liệu lồng sâu 5000 cấp.
