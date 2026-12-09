# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| 1. Xem danh sách (Chế độ 1: Toàn bộ) | Không có | Chuỗi danh sách liên kết (`to_text()`) và tổng số khách (`Tổng: X khách`) | `Lựa chọn không hợp lệ.` (nếu chọn chế độ khác 1, 2) |
| 1. Xem danh sách (Chế độ 2: Phân trang) | Vị trí bắt đầu (chuỗi `str`) | Danh sách khách từng dòng dạng `[vị trí]. [mã]` (tối đa 3 khách) | `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến [tổng]` |
| 2. Đặt cọc | Mã khách (chuỗi `str`) | `Đã nhận cọc của [mã], vị trí [vị trí].` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số` hoặc `Lỗi: Khách [mã] đã có trong danh sách` |
| 3. Ưu tiên | Mã khách (chuỗi `str`), Vị trí chèn (chuỗi `str`) | `Đã chèn [mã] vào vị trí [vị trí].` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`, `Lỗi: Khách [mã] đã có trong danh sách`, `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến [tổng+1]` |
| 4. Hủy | Vị trí cần hủy (chuỗi `str`) | `Đã hủy suất của [mã] (vị trí [vị trí]).` | `Lỗi: Danh sách đặt cọc đang trống`, `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến [tổng]` |
| 5. Thoát | Không có | `Đã lưu danh sách đặt cọc. Tạm biệt!` và kết thúc | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách đặt cọc `customers` thông qua `make_list()` gồm 5 khách ban đầu (`KH101` đến `KH105`).
2. Vòng lặp vô hạn `while True` hiển thị menu chức năng `show_menu()`.
3. Đọc lựa chọn của người dùng (`chon`), loại bỏ khoảng trắng thừa bằng `.strip()`.
4. Phân nhánh xử lý theo giá trị `chon`:
   - **"1"**: Đọc chế độ xem (`che_do`).
     - Nếu `che_do == "1"`: In toàn bộ chuỗi danh sách liên kết và tổng số lượng.
     - Nếu `che_do == "2"`: Đọc vị trí bắt đầu `start_text`, gọi hàm `page(customers, start_text)` để lấy dữ liệu trang và in từng dòng `[vt]. [mã]`. Bắt lỗi `ValueError` nếu vị trí không hợp lệ.
     - Khác: In `Lựa chọn không hợp lệ.`
   - **"2"**: Đọc mã khách, gọi `deposit(customers, ma_nhap)`. Bắt lỗi `ValueError` nếu mã sai định dạng hoặc bị trùng.
   - **"3"**: Đọc mã khách và vị trí chèn, gọi `prioritize(customers, ma_nhap, vt_nhap)`. Kiểm tra mã khách trước, vị trí sau. Bắt lỗi `ValueError` khi gặp dữ liệu không hợp lệ.
   - **"4"**: Đọc vị trí cần hủy, gọi `cancel_at(customers, vt_nhap)`. Bắt lỗi `ValueError` nếu danh sách rỗng, vị trí không phải số nguyên hoặc ngoài khoảng.
   - **"5"**: In thông báo tạm biệt và thoát vòng lặp (`break`).
   - **Mặc định**: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Sơ đồ con trỏ khi chèn, hủy

### A. Sơ đồ chèn ưu tiên vào vị trí $k$ (`insert_at(index, value)` với $index = k - 1$):
1. **Trường hợp $k = 1$ ($index = 0$ - Chèn ở đầu danh sách):**
   - Tạo node mới: `node_moi.next = head`
   - Cập nhật con trỏ head: `head = node_moi`
   - *(Nếu danh sách rỗng thì `tail` cũng trỏ vào `node_moi`)*

2. **Trường hợp $k = n + 1$ ($index = n$ - Chèn ở cuối danh sách):**
   - Gọi `add_last(value)`: `tail.next = node_moi`, sau đó `tail = node_moi`.

3. **Trường hợp $1 < k < n + 1$ (Chèn ở giữa):**
   - Duyệt tìm node đứng ngay trước vị trí cần chèn (`prev` tại chỉ số `index - 1`).
   - Gán liên kết cho node mới: `node_moi.next = prev.next`
   - Cập nhật liên kết node trước: `prev.next = node_moi`

---

### B. Sơ đồ hủy suất ở vị trí $k$ (`remove_at(index)` với $index = k - 1$):
1. **Trường hợp $k = 1$ ($index = 0$ - Xóa ở đầu danh sách):**
   - Lưu giá trị: `gia_tri = head.value`
   - Dịch chuyển head: `head = head.next`
   - *(Nếu `head is None` thì cập nhật `tail = None`)*

2. **Trường hợp $1 < k \le n$ (Xóa ở giữa hoặc cuối danh sách):**
   - Duyệt tìm node đứng ngay trước node cần xóa (`prev` tại chỉ số `index - 1`).
   - Xác định node mục tiêu cần xóa: `muc_tieu = prev.next`
   - Bỏ qua node mục tiêu: `prev.next = muc_tieu.next`
   - Nếu node bị xóa chính là `tail` (`muc_tieu is tail`): Cập nhật lại con trỏ `tail = prev`.

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
| -------------- | ----------------------------- | ----- |
| `count()` | $n$ node (duyệt từ `head` đến hết danh sách) | $O(n)$ |
| `add_last(value)` | $1$ node (truy cập trực tiếp qua con trỏ `tail`) | $O(1)$ |
| `get(index)` | $k = index + 1$ node (tối đa $n$ node) | $O(n)$ |
| `insert_at(index, value)` | $index = 0$: $1$ node; $index = n$: $1$ node (qua `tail`); Ở giữa: $index$ node ($k - 1$ node) | $O(n)$ |
| `remove_at(index)` | $index = 0$: $1$ node; Ở giữa/cuối: $index$ node ($k - 1$ node) | $O(n)$ |
| `check_code(customers, text)` | Tối đa $n$ node (duyệt tìm mã trùng) | $O(n)$ |
| `parse_position(text, largest)` | $0$ node | $O(1)$ |
| `deposit(customers, text)` | Tối đa $n$ node (kiểm tra mã) + $1$ node (`add_last`) + $n$ node (`count`) | $O(n)$ |
| `prioritize(customers, text, position_text)` | Trung bình $O(n)$ (gồm `check_code`, `count`, `parse_position`, `insert_at`) | $O(n)$ |
| `cancel_at(customers, position_text)` | Trung bình $O(n)$ (gồm `count`, `parse_position`, `remove_at`) | $O(n)$ |
| `page(customers, start_text)` | $start$ node để đến vị trí bắt đầu + tối đa $PAGE\_SIZE$ ($3$) node để thu thập | $O(n)$ |

## 5. So với list Python

- **Chèn/Xóa ở vị trí bất kỳ ở giữa danh sách:**
  - **List của Python:** Được triển khai bằng mảng động (dynamic array). Thao tác chèn/xóa ở vị trí $k$ mất thời gian $O(n)$ do phải dịch chuyển tất cả các phần tử nằm đằng sau nó trong bộ nhớ liên tục.
  - **Danh sách liên kết đơn (PreorderList):** Thao tác chèn/xóa thực tế chỉ tốn $O(1)$ công sức cập nhật các con trỏ (`next`), nhưng mất $O(k)$ thời gian để duyệt tìm node đứng trước vị trí cần chèn/xóa.
- **Thêm vào cuối:**
  - **List của Python:** Tốn $O(1)$ amortized (trung bình).
  - **PreorderList:** Tốn $O(1)$ chính xác nhờ duy trì con trỏ `tail`.
- **Truy cập phần tử theo chỉ số (Indexing):**
  - **List của Python:** Tốn $O(1)$ nhờ tính toán địa chỉ bộ nhớ trực tiếp.
  - **PreorderList:** Tốn $O(k)$ do bắt buộc phải duyệt tuần tự từ con trỏ `head`.
- **Bộ nhớ:**
  - **List của Python:** Tiết kiệm bộ nhớ hơn cho mỗi phần tử vì lưu trữ liên tục.
  - **PreorderList:** Tốn thêm bộ nhớ cho biến con trỏ `next` ở mỗi `Node`.
