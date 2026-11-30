"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
    for index, book in enumerate(books, start=1):
        print(f"{index}. {format_book(book)}")
    titles, copies, value = stock_summary(books)
    print(f"Tổng: {titles} đầu sách, {copies} cuốn, trị giá {money(value)}")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    code = input("Mã sách: ").strip().upper()
    book = find_book(books, code)
    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        quantity = input("Số lượng nhập thêm: ")
        stock = add_stock(book, quantity)
        print(f"Đã cộng thêm sách. Tồn mới: {stock}.")
    else:
        title = input("Tên sách: ")
        price = input("Giá bán (đồng): ")
        quantity = input("Số lượng nhập: ")
        new_book = add_book(books, code, title, price, quantity)
        print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Mã sách: ")
    quantity = input("Số lượng bán: ")
    book = sell_book(books, code, quantity)
    print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
        return
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_stock(books, 3), start=1):
        print(f"{index}. {format_book(book)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()
    while True:
        try:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_books(books)
            elif choice == "2":
                receive_menu(books)
            elif choice == "3":
                sell_menu(books)
            elif choice == "4":
                top_menu(books)
            elif choice == "5":
                print("Đã đóng sổ kho. Hẹn gặp lại!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nĐã đóng sổ kho. Hẹn gặp lại!")
            return


if __name__ == "__main__":
    main()
