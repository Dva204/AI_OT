from collections import deque

def duong_di(father, start, end):
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = father[current]
    
    path.reverse()
    return path

def bfs(graph, start, end):
    L = [start] #hàng đợi
    visited = set()
    father = {start:None} #father={x:y} --- y là cha là x

    while True:
        if not L:
            print("Thất bại")
            return None
        
        u = L.pop(0)
        if u == end:
            print("Thành công")
            return duong_di(father, start, end)
        if u not in visited:
            visited.add(u)

            for v in graph[u]:
                if v not in visited:
                    L.append(v)
                    father[v] = u

def dfs(graph, start, end):
    L = [start] #ngăn xếp
    visited = set()
    father = {start:None}
    while True:
        if not L : 
            print("Thất bại")
            return None
        u = L.pop(0)

        if u == end:
            print("Thành công")
            return duong_di(father, start, end)
        if u not in visited:
            visited.add(u)

            for v in graph[u]:
                if v not in visited:
                    L.insert(0, v)
                    father[v] = u


graph = {
    'A' : ['B', 'C', 'D'],
    'B' : ['K'],
    'C' : ['E'],
    'D' : ['F', 'G'],
    'E' : [],
    'F' : [],
    'G' : ['H'],
    'H' : [],
    'K' : []
}                                        

print("Tìm kiếm sâu : ", dfs(graph, 'A', 'H'))
print("Tìm kiếm rộng: ", bfs(graph, 'A', 'H'))
