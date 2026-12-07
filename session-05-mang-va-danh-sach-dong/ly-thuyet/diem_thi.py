"""Nghiệp vụ quản lý danh sách điểm thi bằng mảng tĩnh (mô phỏng danh sách)."""


class ScoreData:
    def __init__(self, capacity=100):
        """Khởi tạo danh sách điểm thi với sức chứa capacity."""
        self._size = 0
        self._capacity = capacity
        self._data = [None] * capacity

    def __size__(self):
        """Trả về số phần tử hiện có của danh sách."""
        return self._size

    def _getitem(self, k):
        """Lấy giá trị điểm thi tại vị trí k."""
        if self._size == 0:
            print("Danh sách chưa có phần tử nào")
            return None
        elif k < 0 or k > self._size - 1:
            print("Chỉ số vượt ngoài khoảng của mảng")
            return None
        else:
            return self._data[k]

    def _additem(self, k, v):
        """Thêm 1 giá trị điểm thi v vào vị trí k của danh sách.
        Nếu k ngoài khoảng [0, _size - 1] thì thêm vào cuối danh sách."""
        if self._size == self._capacity:
            print("Danh sách đã đầy")
            return False
        elif k < 0 or k > self._size - 1:
            # Thêm phần tử vào cuối danh sách
            self._data[self._size] = v
            self._size += 1
            return True
        else:
            # Dồn các phần tử từ vị trí k về sau 1 ô rồi chèn v vào vị trí k
            for i in range(self._size, k, -1):
                self._data[i] = self._data[i - 1]
            self._data[k] = v
            self._size += 1
            return True

    def _insertitem(self, k, v):
        """Cập nhật giá trị tại vị trí k của danh sách thành v."""
        if self._size == 0:
            print("Danh sách rỗng")
            return False
        elif not 0 <= k < self._size:
            print("Chỉ số vượt ngoài khoảng của mảng")
            return False
        else:
            self._data[k] = v
            return True

    def _pop(self, k=-1):
        """Lấy 1 phần tử ở vị trí k (mặc định cuối danh sách) và loại bỏ khỏi danh sách."""
        if self._size == 0:
            print("Danh sách rỗng")
            return None
        if k == -1:
            k = self._size - 1
        if k < 0 or k > self._size - 1:
            print("Chỉ số vượt ngoài khoảng của mảng")
            return None
        temp = self._data[k]
        for i in range(k, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return temp

    def _viewlist(self):
        """Hiển thị tất cả các phần tử của danh sách."""
        if self._size == 0:
            print("Danh sách rỗng")
        else:
            for i in range(0, self._size):
                print(self._data[i], " ", end="")
            print()
