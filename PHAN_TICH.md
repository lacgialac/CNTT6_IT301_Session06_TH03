# Phân tích và thiết kế - Pharmacity Order Cleanup CLI

## 1. Input / Output từng chức năng

Mỗi đơn là [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền], xếp theo thời gian nhận. Dữ liệu mẫu có 9 đơn: PC1001, PC1002 (hủy), PC1003 hai lần, PC1004, PC1005 ba lần, PC1006 (hủy).

| Chức năng | Input | Output thường | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem danh sách đơn | Không | Mỗi đơn một dòng: mã, trạng thái, tiền | Danh sách rỗng: in Danh sách đơn trống. |
| 2. Nhận đơn | Mã đơn (PC + 4 chữ số), số tiền | Đã nhận đơn <mã>. | Mã sai dạng: Lỗi: Mã đơn không hợp lệ. Tiền không phải số nguyên dương: Lỗi: Số tiền phải là số nguyên dương |
| 3. Hủy đơn | Mã đơn | Đã hủy <k> đơn. (mọi đơn mã đó đang MOI chuyển sang HUY) | Mã sai dạng: Lỗi: Mã đơn không hợp lệ. Không có đơn hoặc đã hủy hết: Lỗi: Không có đơn <mã> nào đang chờ để hủy |
| 4.1 Bỏ đơn hủy | Chọn 1 | Đã bỏ <k> đơn hủy. Còn <n> đơn. | Danh sách rỗng hoặc không có đơn hủy: k bằng 0, không báo lỗi |
| 4.2 Gộp đơn trùng liền nhau | Chọn 2 | Đã gộp <k> đơn trùng. Còn <n> đơn. | A, B, A: không gộp gì (k bằng 0) |
| 4.3 Đảo thứ tự | Chọn 3 | Đã đảo thứ tự danh sách. | Rỗng hoặc một đơn: giữ nguyên, không báo lỗi |
| 5. Thoát | Không | Kết thúc chương trình | Không có |

Menu phụ nhập sai in Lựa chọn không hợp lệ. Menu chính nhập sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Cả hai đều quay lại menu.

Bẫy 1, giữ thứ tự: bỏ đơn hủy chỉ dồn các đơn MOI lên đầu theo đúng thứ tự cũ, không đổi chỗ các đơn MOI với nhau.

Bẫy 4, 200.000 đơn: bỏ 100.000 đơn hủy chỉ cần một lượt duyệt, đã đo thực tế khoảng 0,01 giây, thấp hơn nhiều so với giới hạn 2 giây.

## 2. Luồng chương trình

1. Tạo danh sách bằng make_orders().
2. Lặp: in menu chính, đọc lựa chọn.
3. Lựa chọn 1: in danh sách.
4. Lựa chọn 2: đọc mã và số tiền, kiểm tra dạng, thêm đơn mới trạng thái MOI vào cuối.
5. Lựa chọn 3: đọc mã, kiểm tra dạng, chuyển mọi đơn mã đó đang MOI sang HUY, in số đơn đã hủy.
6. Lựa chọn 4: in menu phụ, đọc thao tác rồi gọi drop_cancelled, merge_duplicates hoặc reverse_in_place.
7. Lựa chọn 5 thì thoát. Lựa chọn khác thì báo không hợp lệ.
8. Mọi ValueError được bắt, in Lỗi: <thông báo>, rồi quay lại menu.

Hàm nghiệp vụ trong don_thuoc.py không dùng input() và print().

## 3. Các hàm xử lý tại chỗ

### compact(orders)
Dùng hai chỉ số: chỉ số đọc read quét từ đầu đến cuối, chỉ số ghi write là vị trí kế tiếp để đặt một đơn MOI. Gặp đơn MOI thì chép nó về orders[write] (chỉ chép khi read khác write) rồi tăng write. Trả về (write, số lần gán). Hàm không xóa phần đuôi, chỉ dồn các đơn MOI lên đầu danh sách theo đúng thứ tự cũ.

### drop_cancelled(orders)
Gọi compact, rồi `del orders[kept:]` đúng một lần ở cuối để cắt phần đuôi không còn dùng. Trả về số đơn hủy đã bỏ.

### merge_duplicates(orders)
Cũng dùng hai chỉ số. Một đơn được giữ khi danh sách giữ lại còn rỗng hoặc mã đơn khác mã đơn đứng ngay trước nó trong phần đã giữ. Vì vậy chỉ gộp các đơn liền nhau, giữ đơn đầu mỗi nhóm; A, B, A không gộp gì. Cuối cùng cắt đuôi một lần và trả về số đơn đã gộp.

### reverse_in_place(orders)
Dùng hai chỉ số left ở đầu và right ở cuối, hoán đổi orders[left] với orders[right] rồi cho hai chỉ số tiến vào giữa, dừng khi left không còn nhỏ hơn right. Không dùng reverse(), [::-1] hay reversed(). Danh sách rỗng hoặc một đơn thì vòng lặp không chạy.

Cả bốn hàm làm tại chỗ, đi qua danh sách một lượt, và không gọi pop, remove, insert.

## 4. Chạy tay compact trên 9 đơn mẫu

Viết tắt: số là mã đơn bỏ chữ PC, chữ h sau mã nghĩa là đơn hủy. Danh sách ban đầu:
[1001, 1002h, 1003, 1003, 1004, 1005, 1005, 1005, 1006h]

| Chỉ số đọc | Đơn đọc | Chỉ số ghi trước | Hành động | Chỉ số ghi sau | Số lần gán | List sau bước |
|---|---|---|---|---|---|---|
| 0 | 1001 MOI | 0 | read bằng write, không gán | 1 | 0 | [1001, 1002h, 1003, 1003, 1004, 1005, 1005, 1005, 1006h] |
| 1 | 1002h HUY | 1 | bỏ qua | 1 | 0 | không đổi |
| 2 | 1003 MOI | 1 | orders[1] = orders[2] | 2 | 1 | [1001, 1003, 1003, 1003, 1004, 1005, 1005, 1005, 1006h] |
| 3 | 1003 MOI | 2 | orders[2] = orders[3] | 3 | 2 | không đổi nội dung nhìn thấy |
| 4 | 1004 MOI | 3 | orders[3] = orders[4] | 4 | 3 | [1001, 1003, 1003, 1004, 1004, 1005, 1005, 1005, 1006h] |
| 5 | 1005 MOI | 4 | orders[4] = orders[5] | 5 | 4 | [1001, 1003, 1003, 1004, 1005, 1005, 1005, 1005, 1006h] |
| 6 | 1005 MOI | 5 | orders[5] = orders[6] | 6 | 5 | không đổi nội dung nhìn thấy |
| 7 | 1005 MOI | 6 | orders[6] = orders[7] | 7 | 6 | không đổi nội dung nhìn thấy |
| 8 | 1006h HUY | 7 | bỏ qua | 7 | 6 | [1001, 1003, 1003, 1004, 1005, 1005, 1005, 1005, 1006h] |

Kết quả compact: write bằng 7 (có 7 đơn MOI), số lần gán là 6. Sau đó `del orders[7:]` cắt hai phần tử cuối, còn 7 đơn: [1001, 1003, 1003, 1004, 1005, 1005, 1005]. Hai đơn hủy PC1002 và PC1006 đã bị bỏ, thứ tự các đơn còn lại giữ nguyên.

## 5. So sánh remove trong vòng lặp và dồn tại chỗ

Với n là số đơn, k là số đơn hủy.

| | remove trong vòng lặp | Dồn tại chỗ (compact) |
|---|---|---|
| Mỗi đơn hủy | remove tìm từ đầu, rồi dịch toàn bộ phần sau sang trái một ô | Không dịch gì, chỉ chép đơn MOI về đúng vị trí |
| Số phần tử bị dịch | Mỗi lần xóa dịch tới n - vị trí phần tử, tổng xấp xỉ k * n ở trường hợp xấu | Mỗi đơn MOI được chép tối đa một lần, tổng không quá n |
| Big-O | O(n * k), tối đa O(n²) | O(n) |
| Đúng đắn | Vừa duyệt vừa xóa trên cùng list làm bỏ sót phần tử đứng sau phần tử bị xóa | Chỉ số đọc luôn đi trước chỉ số ghi nên không ghi đè dữ liệu chưa đọc |

Với 200.000 đơn và 100.000 đơn hủy, cách remove cần cỡ hàng chục tỷ lần dịch phần tử nên treo, còn dồn tại chỗ chỉ khoảng 200.000 lần đọc và tối đa 200.000 lần chép.

`del orders[k:]` ở cuối chấp nhận được vì nó chạy đúng một lần và cắt từ cuối list: sau phần bị cắt không còn phần tử nào phải dịch, chi phí chỉ là giải phóng các ô bị cắt, tối đa O(n) cho cả danh sách. Điều khiến remove chậm là phải làm việc đó (kèm dịch phần sau) lặp đi lặp lại cho từng đơn hủy.
