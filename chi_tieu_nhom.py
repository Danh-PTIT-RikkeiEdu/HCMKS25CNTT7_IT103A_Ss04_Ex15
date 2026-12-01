"""Thống kê chi tiêu theo nhóm lồng nhau trên màn hình "Quản lý chi tiêu" của ví MoMo."""


def total_spending(items):
    # Tổng tiền của mọi giao dịch trong items, kể cả giao dịch nằm trong các nhóm con.
    # Mỗi phần tử là một số tiền (số nguyên) hoặc một nhóm con (list).
    total = 0
    for item in items:
        if type(item) == list:
            total = total + total_spending(item)
        else:
            total = total + item
    return total


def count_transactions(items):
    # Số giao dịch (số tiền) trong items, kể cả trong các nhóm con.
    count = 0
    for item in items:
        if type(item) == list:
            count = count + count_transactions(item)
        else:
            count = count + 1
    return count


def deepest_level(items):
    # Số cấp sâu nhất: list không có nhóm con là 1 cấp.
    deepest = 1
    for item in items:
        if type(item) == list:
            level = deepest_level(item) + 1
            if level > deepest:
                deepest = level
    return deepest


def total_spending_loop(items):
    # Tính tổng chi tiêu bằng vòng lặp và danh sách tạm (stack), không dùng đệ quy.
    total = 0
    stack = [items]
    while len(stack) > 0:
        current = stack.pop()
        for i in range(len(current)):
            item = current[i]
            if type(item) == list:
                stack.append(item)
            else:
                total = total + item
    return total


if __name__ == "__main__":
    spending = [120000, [45000, 30000], 15000]
    print("Tổng chi tiêu:", total_spending(spending))
    print("Số giao dịch:", count_transactions([120000, 45000, 15000]))
    print("Số cấp sâu nhất:", deepest_level([120000, [45000, [30000]]]))
    print("Tháng chưa có giao dịch:", total_spending([]))

    print("Thử 1 (hoàn tiền ngoài):", total_spending([100000, -30000]))
    print("Thử 2 (hoàn tiền trong nhóm):", total_spending([120000, [45000, -45000]]))
    print("Thử 3 (đếm có nhóm con):", count_transactions([120000, [45000, 30000]]))
    print("Thử 4 (đếm có nhóm rỗng):", count_transactions([120000, []]))
    print("Thử 5 (nhóm sâu đứng đầu):", deepest_level([[[30000]], [45000]]))

    deep_data = [50000]
    for i in range(4999):
        deep_data = [deep_data]
    print("Thử 6 (5000 cấp dùng vòng lặp):", total_spending_loop(deep_data))
