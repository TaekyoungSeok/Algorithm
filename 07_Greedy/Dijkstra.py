import heapq


def dijkstra(vertices, edges, start):
    graph = {}
    d = {}
    prev = {}

    for v in vertices:
        graph[v] = []
        d[v] = float("inf")
        prev[v] = None

    # 방향 그래프이므로 u에서 v로 가는 간선만 저장
    for u, v, weight in edges:
        graph[u].append((v, weight))

    visited = set()
    d[start] = 0
    queue = [(0, start)]

    while queue:
        cost, u = heapq.heappop(queue)

        if u in visited:
            continue

        visited.add(u)

        for v, weight in graph[u]:
            new_cost = cost + weight  # d[u] + weight(u, v)

            if v not in visited and new_cost < d[v]:
                d[v] = new_cost
                prev[v] = u
                heapq.heappush(queue, (d[v], v))

    return d, prev


def get_path(prev, start, end):
    path = []
    current = end

    while current is not None:
        path.append(current)

        if current == start:
            path.reverse()
            return path

        current = prev[current]

    return []


if __name__ == "__main__":
    vertices = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    edges = [
        ("B", "A", 35),
        ("B", "C", 126),
        ("B", "F", 150),
        ("A", "E", 247),
        ("C", "D", 117),
        ("C", "F", 162),
        ("C", "G", 220),
        ("F", "E", 82),
        ("F", "G", 154),
        ("F", "H", 120),
        ("E", "H", 98),
        ("G", "I", 106),
    ]

    start = "B"
    end = "I"

    d, prev = dijkstra(vertices, edges, start)
    path = get_path(prev, start, end)

    if path:
        print("최단 거리:", d[end])
        print("최단 경로:", " -> ".join(path))
    else:
        print("도달할 수 없습니다.")