import logging
from pathlib import Path
curr_file = Path(__file__).resolve()

log_dir = curr_file.parent

log_path = log_dir / "pos_logic.log"

logging.basicConfig(
    filename = str(log_path),
    filemode = "a",
    level=logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


def display_menu():
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def show_drink_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


def calculate_total(order_list: list) -> int:
    total = 0
    for item in order_list:
        drink_info = DRINK_MENU.get(item["code"])
        if drink_info:
            total += drink_info["price"] * item["quantity"]
    return total


def add_to_order(drink_code: str, quantity: int) -> dict:
    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise KeyError("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")

    if quantity <= 0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise ValueError("Số lượng phải lớn hơn 0!")

    return {"code": drink_code, "quantity": quantity}


def view_order(order_list: list):
    if not order_list:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | {'Số lượng':<8} | {'Thành tiền'}")
    print("-" * 64)
    
    for item in order_list:
        drink = DRINK_MENU[item["code"]]
        item_total = drink["price"] * item["quantity"]
        print(
            f"{item['code']:<6} | "
            f"{drink['name']:<20} | "
            f"{drink['price']:,:<8} | "
            f"{item['quantity']:<8} | "
            f"{item_total:,} VNĐ"
        )
    print("-" * 64)
    total_amount = calculate_total(order_list)
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")


def add_to_order(order_list: list):
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ").strip().upper()
    
    try:
        quantity_input = input("Nhập số lượng: ").strip()
        quantity = int(quantity_input)
        
        new_item = add_to_order(drink_code, quantity)
        order_list.append(new_item)
        
        logging.info(f"Added {quantity} of {drink_code} to order")
        print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']} vào giỏ hàng.")
        
    except ValueError as error:
        if "invalid literal" in str(error):
            print("Vui lòng nhập số lượng là một số nguyên!")
            logging.error("ValueError - Invalid quantity input")
        else:
            print(error)


def checkout(order_list: list) -> list:
    if not order_list:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return order_list

    print("\n--- THANH TOÁN ---")
    total_amount = calculate_total(order_list)
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")
    
    confirm = input(f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ").strip().lower()
    
    match confirm:
        case "y":
            print("Thanh toán thành công.")
            logging.info("Checkout successful")
            print("Giỏ hàng đã được làm trống.")
            return []
        case "n":
            print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
        case _:
            print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")
            
    return order_list


def shutdown():
    logging.info("Cashier logged out. System shutdown.")
    print("Đã thoát ca làm việc. Hẹn gặp lại!")


def main():
    current_order = []

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_drink_menu()
            case "2":
                add_to_order(current_order)
            case "3":
                view_order(current_order)
            case "4":
                current_order = checkout(current_order)
            case "5":
                shutdown()
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")


main()