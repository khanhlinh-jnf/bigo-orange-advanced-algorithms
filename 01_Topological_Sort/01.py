def init_graph(n, m):
    # Tạo danh sách kề và mảng đếm điều kiện (indegree)
    adj = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)  # u làm trước v
        indegree[v] += 1  # v bị tăng thêm 1 điều kiện ràng buộc
        
    return adj, indegree


def kahn(n, adj, indegree):
    # Bước 1: Tìm các việc không vướng điều kiện nào để cho vào danh sách chờ
    ready = []
    for i in range(1, n + 1):
        if indegree[i] == 0:
            ready.append(i)
            
    res = []
    
    # Bước 2: Tiến hành làm việc
    while ready:
        ready.sort()         # Sắp xếp từ nhỏ đến lớn
        u = ready.pop(0)     # Lấy ngay thằng nhỏ nhất ở đầu danh sách (vị trí số 0)
        res.append(u)        # Hoàn thành việc u
        
        # Bước 3: Mở khóa cho các việc tiếp theo phụ thuộc vào u
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                ready.append(v)
                
    return res


def main():
    n, m = map(int, input().split())
    
    adj, indegree = init_graph(n, m)
    res = kahn(n, adj, indegree)
    
    # Nếu làm đủ số lượng n công việc thì in ra, ngược lại là thất bại
    if len(res) == n:
        print(*(res))
    else:
        print("Sandro fails.")


main()