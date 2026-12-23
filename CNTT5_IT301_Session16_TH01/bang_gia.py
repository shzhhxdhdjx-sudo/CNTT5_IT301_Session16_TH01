"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""

MIN_PRICE = 1000
MAX_PRICE = 500000


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    if isinstance(text, bool):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    if isinstance(text, int):
        price = text
    elif isinstance(text, str):
        raw = text.strip()
        if not raw or not raw.isdigit():
            raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
        price = int(raw)
    else:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    if price < MIN_PRICE or price > MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().lower()
    if not target:
        return -1
    for i, item in enumerate(items):
        if item[0].strip().lower() == target:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")

    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")

    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có mặt hàng {clean_name}")

    new_price = check_price(price_text)
    old_price = items[idx][1]
    items[idx][1] = new_price
    return (items[idx][0], old_price, new_price)


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    copied = [[item[0], item[1]] for item in items]
    n = len(copied)

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            price_j = copied[j][1]
            price_min = copied[min_idx][1]
            if price_j < price_min:
                min_idx = j
            elif price_j == price_min:
                if copied[j][0].strip().lower() < copied[min_idx][0].strip().lower():
                    min_idx = j
        if min_idx != i:
            copied[i], copied[min_idx] = copied[min_idx], copied[i]

    return copied


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)
    if n < 1:
        raise ValueError("Số mặt hàng phải từ 1 đến 0")

    if isinstance(k_text, bool):
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")

    if isinstance(k_text, int):
        k = k_text
    elif isinstance(k_text, str):
        raw = k_text.strip()
        if not raw or not raw.isdigit():
            raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")
        k = int(raw)
    else:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")

    sorted_items = sort_by_price(items)
    return sorted_items[:k]