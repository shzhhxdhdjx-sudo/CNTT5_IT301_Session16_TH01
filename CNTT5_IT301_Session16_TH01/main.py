"""Chương trình menu dòng lệnh bảng giá Bách Hóa Xanh. Chạy: python main.py"""

from bang_gia import add_item, cheapest, make_items, sort_by_price, update_price


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Hành lá - 8000 đ/kg"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_items()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print(f"Đang có {len(items)} mặt hàng. Tạm biệt!")
            break

        if choice == "1":
            rows = sort_by_price(items)
            show_rows(rows)
        elif choice == "2":
            try:
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                added_name = add_item(items, name, price_text)
                print(f"Đã thêm {added_name}")
            except (ValueError, EOFError) as exc:
                print(f"Lỗi: {exc}")
        elif choice == "3":
            try:
                name = input("Tên mặt hàng: ")
                price_text = input("Giá mới (đồng/kg): ")
                updated_name, old_price, new_price = update_price(items, name, price_text)
                print(f"Đã đổi giá {updated_name}: {old_price} -> {new_price}")
            except (ValueError, EOFError) as exc:
                print(f"Lỗi: {exc}")
        elif choice == "4":
            try:
                k_text = input("Nhập k: ")
                rows = cheapest(items, k_text)
                show_rows(rows)
            except (ValueError, EOFError) as exc:
                print(f"Lỗi: {exc}")
        elif choice == "5":
            print(f"Đang có {len(items)} mặt hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()