class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]

        return x

    """ def find(self, x):
            root = x

            while root != self.parent[root]:
                root = self.parent[root]

            while x != root:
                parent = self.parent[x]
                self.parent[x] = root
                x = parent

            return root """

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX != rootY:
            self.parent[rootY] = rootX

def kruskal(vertices, edges):
    vertexIndex = {vertex: i for i, vertex in enumerate(vertices)}
    ds = DisjointSet(len(vertices))

    sortedEdges = sorted(edges, key = lambda edge: edge[2])
    mst = []

    for u, v, weight in sortedEdges:
        x = vertexIndex[u]
        y = vertexIndex[v]

        if ds.find(x) == ds.find(y):
            continue

        mst.append((u, v, weight))
        ds.union(x, y)

        if len(mst) == len(vertices) - 1:
            break

    return mst

if __name__ == "__main__":
    vertices = list("ABCDEFGHI")
    edges = [
        ("A", "B", 35), ("A", "E", 247),
        ("B", "C", 126), ("B", "F", 150),
        ("C", "D", 117), ("C", "F", 162), ("C", "G", 220),
        ("E", "F", 82), ("E", "H", 98),
        ("F", "G", 154), ("F", "H", 120),
        ("G", "I", 106)
    ]

    mst = kruskal(vertices, edges)
    totalWeight = sum(weight for u, v, weight in mst)

    for u, v, weight in mst:
        print(f"{u}-{v}: {weight}")

    print("총비용:", totalWeight)