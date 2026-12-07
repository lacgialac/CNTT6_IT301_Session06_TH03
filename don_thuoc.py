NEW = "MOI"
CANCELLED = "HUY"


def make_orders():
    return [
        ["PC1001", NEW, 150000],
        ["PC1002", CANCELLED, 80000],
        ["PC1003", NEW, 220000],
        ["PC1003", NEW, 220000],
        ["PC1004", NEW, 95000],
        ["PC1005", NEW, 310000],
        ["PC1005", NEW, 310000],
        ["PC1005", NEW, 310000],
        ["PC1006", CANCELLED, 60000],
    ]


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_code(text):
    code = text.strip().upper()
    if len(code) != 6 or not code.isascii() or not code.startswith("PC") or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ")
    return code


def parse_amount(text):
    s = text.strip()
    if not s.isascii() or not s.isdigit() or int(s) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return int(s)


def add_order(orders, code, amount):
    orders.append([code, NEW, amount])


def cancel_order(orders, code):
    count = 0
    for order in orders:
        if order[0] == code and order[1] == NEW:
            order[1] = CANCELLED
            count += 1
    if count == 0:
        raise ValueError(f"Không có đơn {code} nào đang chờ để hủy")
    return count


def compact(orders):
    write = 0
    assignments = 0
    for read in range(len(orders)):
        if orders[read][1] == NEW:
            if read != write:
                orders[write] = orders[read]
                assignments += 1
            write += 1
    return write, assignments


def drop_cancelled(orders):
    kept, _ = compact(orders)
    removed = len(orders) - kept
    del orders[kept:]
    return removed


def merge_duplicates(orders):
    write = 0
    for read in range(len(orders)):
        if write == 0 or orders[read][0] != orders[write - 1][0]:
            orders[write] = orders[read]
            write += 1
    removed = len(orders) - write
    del orders[write:]
    return removed


def reverse_in_place(orders):
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
