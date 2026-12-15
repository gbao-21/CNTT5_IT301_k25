"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        linked = LinkedQueue()
        dq = deque(range(n))
        for i in range(n):
            linked.enqueue(i)
        def lay_list():
            while ds:
                ds.pop(0)
        def lay_linked():
            while not linked.is_empty():
                linked.dequeue()
        def lay_deque():
            while dq:
                dq.popleft()
        a = timeit.timeit(lay_list, number=1) * 1000
        b = timeit.timeit(lay_linked, number=1) * 1000
        c = timeit.timeit(lay_deque, number=1) * 1000
        ket_qua.append((n, round(a, 1), round(b, 1), round(c, 1)))
    return ket_qua
