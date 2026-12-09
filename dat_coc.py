"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        dem = 0
        curr = self.head
        while curr is not None:
            dem = dem + 1
            curr = curr.next
        return dem

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node_moi = Node(value)
        if self.tail is None:          # danh sách đang rỗng
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        curr = self.head
        buoc = 0
        while curr is not None and buoc < index:
            curr = curr.next
            buoc = buoc + 1
        if curr is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return curr.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        n = self.count()
        if index < 0 or index > n:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            node_moi = Node(value, next=self.head)
            self.head = node_moi
            if self.tail is None:      # trước đó danh sách rỗng
                self.tail = node_moi
            return

        if index == n:
            self.add_last(value)
            return

        # Trường hợp chèn ở giữa: duyệt tới node đứng ngay trước vị trí index
        prev = self.head
        for _ in range(0, index - 1):
            prev = prev.next
        node_moi = Node(value, next=prev.next)
        prev.next = node_moi

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        n = self.count()
        if index < 0 or index >= n:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            gia_tri = self.head.value
            self.head = self.head.next
            if self.head is None:      # danh sách trở thành rỗng
                self.tail = None
            return gia_tri

        # Duyệt tới node đứng ngay trước node cần xóa
        prev = self.head
        for _ in range(0, index - 1):
            prev = prev.next
        muc_tieu = prev.next
        gia_tri = muc_tieu.value
        prev.next = muc_tieu.next
        if muc_tieu is self.tail:      # xóa đúng node cuối cùng
            self.tail = prev
        return gia_tri


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    ma = text.strip().upper()
    # Kiểm tra đúng dạng: "KH" + đúng 3 chữ số (tổng 5 ký tự)
    if len(ma) != 5 or not ma.startswith("KH") or not ma[2:5].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # Kiểm tra trùng mã bằng cách duyệt liên kết đơn
    curr = customers.head
    while curr is not None:
        if curr.value == ma:
            raise ValueError("Khách " + ma + " đã có trong danh sách")
        curr = curr.next

    return ma


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    s = text.strip()
    try:
        pos = int(s)
        # Chặn trường hợp bool hoặc số không nguyên hợp lệ nếu cần
    except:
        raise ValueError("Vị trí phải là số nguyên")

    if pos < 1 or pos > largest:
        raise ValueError("Vị trí phải từ 1 đến " + str(largest))
    return pos


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    ma = check_code(customers, text)
    customers.add_last(ma)
    vi_tri_moi = customers.count()
    return (ma, vi_tri_moi)


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    # Luôn kiểm tra mã khách trước vị trí
    ma = check_code(customers, text)
    pos = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos - 1, ma)
    return (ma, pos)


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    if customers.head is None:
        raise ValueError("Danh sách đặt cọc đang trống")
    tong = customers.count()
    pos = parse_position(position_text, tong)
    ma = customers.remove_at(pos - 1)
    return (ma, pos)


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    tong = customers.count()
    start = parse_position(start_text, tong)

    # Duyệt tới node tại vị trí start (chỉ số 0-based là start - 1)
    curr = customers.head
    buoc = 0
    while curr is not None and buoc < start - 1:
        curr = curr.next
        buoc = buoc + 1

    # Thu thập tối đa PAGE_SIZE (3) phần tử kèm vị trí 1-based
    ket_qua = []
    vt = start
    dem = 0
    while curr is not None and dem < PAGE_SIZE:
        ket_qua.append((vt, curr.value))
        curr = curr.next
        vt = vt + 1
        dem = dem + 1

    return ket_qua