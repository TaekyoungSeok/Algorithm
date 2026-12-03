import heapq


def prim(vertices, edges, start):
    graph = {}
    d = {}
    tree = {}

    for v in vertices:
        graph[v] = []
        d[v] = float("inf")
        tree[v] = None

    # 무방향 그래프이므로 양쪽 인접 리스트에 저장
    for u, v, weight in edges:
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    visited = set()
    mst = []
    total_weight = 0

    d[start] = 0
    queue = [(0, start)]

    while queue and len(visited) < len(vertices):
        cost, u = heapq.heappop(queue)

        if u in visited:
            continue

        visited.add(u)

        # 시작 정점은 연결 간선 없이 트리에 들어감
        if u != start:
            mst.append((tree[u], u, cost))
            total_weight += cost

        for v, weight in graph[u]:
            if v not in visited and weight < d[v]:
                d[v] = weight
                tree[v] = u
                heapq.heappush(queue, (d[v], v))

    if len(visited) != len(vertices):
        return None, None

    return mst, total_weight


if __name__ == "__main__":
    vertices = ["A", "B", "C", "D", "E"]
    edges = [
        ("A", "B", 100),
        ("A", "C", 89),
        ("A", "D", 77),
        ("B", "D", 55),
        ("C", "D", 32),
        ("D", "E", 99),
        ("B", "E", 111),
    ]

    mst, total_weight = prim(vertices, edges, "A")

    if mst is None:
        print("MST를 만들 수 없습니다.")
    else:
        for u, v, weight in mst:
            print(f"{u} - {v}: {weight}")

        print("총 가중치:", total_weight)