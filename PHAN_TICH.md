# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

Kho là list các dòng `[mã, tên, số cuốn tồn, giá bán]`. Các hàm nghiệp vụ nhận dữ liệu qua tham số và trả kết quả hoặc ValueError; chỉ main.py mới đọc bàn phím và in ra màn hình.

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | List kho | Mỗi sách một dòng, đánh số từ 1; tổng số đầu sách, số cuốn và giá trị | Kho rỗng: `Kho sách đang trống.`, tổng là 0 đầu sách, 0 cuốn, 0đ |
| 2. Nhập sách đã có | Mã chuỗi, số lượng chuỗi | Tìm mã không phân biệt hoa thường; cộng tồn, in tồn mới | `Lỗi: Số lượng phải là số nguyên dương` nếu rỗng, chữ, số thực, 0 hoặc âm |
| 2. Thêm đầu sách | Mã, tên, giá và số lượng dạng chuỗi | Chuẩn hóa mã chữ hoa; thêm một dòng mới ở cuối | Mã trống; mã đã tồn tại; tên trống; giá không nguyên dương; số lượng không nguyên dương |
| 3. Bán sách | Mã, số lượng | Trừ tồn, trả lại dòng sách, in tên và tồn còn lại | Mã không có; số lượng sai; không đủ sách; dữ liệu kho giữ nguyên khi lỗi |
| 4. Top 3 | List kho | Tối đa 3 sách, tồn giảm dần; bằng tồn giữ thứ tự cũ | Kho rỗng: `Kho sách đang trống.` |
| Menu | Chuỗi lựa chọn 1–5 | Chạy chức năng rồi trở về menu; 5 kết thúc | Sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các thông báo nghiệp vụ của add_book theo thứ tự xác thực:

1. `Mã sách không được để trống`.
2. `Mã sách <MÃ> đã có trong kho`.
3. `Tên sách không được để trống`.
4. `Giá bán phải là số nguyên dương`.
5. `Số lượng phải là số nguyên dương`.

sell_book báo `Mã sách <MÃ> không có trong kho` nếu không tìm thấy, hoặc `Không đủ sách: còn <n> cuốn` nếu bán quá tồn. Lớp menu thêm tiền tố `Lỗi: `. Bán đúng số tồn hợp lệ và tồn mới bằng 0. Việc xác thực hoàn tất trước khi append hoặc thay đổi tồn nên dữ liệu sai không tạo thay đổi một phần.

stock_summary trả `(len(books), tổng tồn, tổng tồn × giá)` theo từng đầu sách. Kho mẫu có 5 đầu sách, 74 cuốn và giá trị 6.867.000 đồng. Giá trị tồn không phải chỉ cộng giá bán của các đầu sách.

## 2. Luồng chương trình

```text
books = bản sao dữ liệu mẫu
lặp:
    in menu, đọc lựa chọn
    1: in từng sách, rồi thống kê tổng
    2: đọc mã và tìm sách
       có: in thông tin, đọc lượng nhập, cộng tồn
       chưa có: đọc tên, giá, lượng nhập, kiểm tra rồi thêm
    3: đọc mã và lượng bán, kiểm tra rồi trừ tồn
    4: lấy top 3 từ bản sao đã sắp, in các dòng
    5: in lời chào, kết thúc
    khác: in thông báo menu sai
    nếu ValueError: in Lỗi và tiếp tục menu
```

Với thêm sách mới, menu đọc đủ các trường rồi gọi nghiệp vụ, giúp kịch bản nhập liên tiếp không bị lệch. Giá và số lượng dùng hàm parse_positive có sẵn, các hàm đã được ghi “Có sẵn” giữ nguyên. EOF hoặc Ctrl+C được xử lý để đóng chương trình gọn gàng.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Nếu gọi books.sort() trực tiếp, thứ tự kho gốc thay đổi sau khi người dùng chỉ xem báo cáo; điều này vi phạm yêu cầu. Dùng sorted tạo một list mới tham chiếu các dòng sách, khóa là số tồn, reverse=True, sau đó lấy k phần tử đầu. Python sort ổn định nên hai sách cùng tồn 25 vẫn xuất hiện FB002 rồi FB004 như trong kho. Không có phép gán vào dòng sách khi xem top.

List bản sao và vùng nhớ tạm sắp xếp dùng O(n); phần kết quả có tối đa k tham chiếu, với top 3 là số lượng cố định. Đây là bản sao nông: không nhân bản mọi trường của từng cuốn sách. Kho ít hơn 3 đầu sách thì trả toàn bộ, kho rỗng trả list rỗng.

## 4. Big-O

Gọi n là số đầu sách, coi độ dài mã và tên bị chặn, phép toán số nguyên là O(1) theo mô hình môn học.

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho | O(n) | Duyệt để in và duyệt thống kê; hai lượt nối tiếp vẫn O(n) |
| 2. Nhập sách | O(n) xấu nhất | Tìm mã tuần tự; thêm cuối amortized O(1) sau xác thực |
| 3. Bán sách | O(n) xấu nhất | Tìm mã, rồi kiểm tra và trừ tồn O(1) |
| 4. Top 3 | O(n log n) xấu nhất | Sắp xếp bản sao rồi lấy ba dòng |

stock_summary và tìm kiếm chỉ dùng vài biến, O(1) bộ nhớ phụ; top dùng O(n). Thêm đầu sách mới làm dữ liệu kho tăng một dòng, là thay đổi đầu ra của chức năng.

## Kiểm chứng và nguồn

Chạy `python kiem_tra.py`: 7/7 mục kiểm tra gốc, gồm kịch bản nhập liệu của main.py. Không chỉnh sửa bộ kiểm tra. Kết quả lưu tại KET_QUA.txt.

Nguồn khung: https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-02-thuc-hanh-cli/bai-02

Bản mã và phân tích có sự hỗ trợ của OpenAI Codex; thông tin này được ghi minh bạch trong README.
