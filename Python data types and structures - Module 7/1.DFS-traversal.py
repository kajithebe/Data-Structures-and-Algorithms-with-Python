def DFS(graph, u, visited=None):
    """
    Perform Depth-First Search of the undiscovered portion of the graph starting at Vertex u.
    """
    if visited is None:
        visited = {u: None}

    for neighbor in graph.get_adj_map()[u]:
        if neighbor not in visited:
            visited[neighbor] = u
            DFS(graph, neighbor, visited)

    return visited

#Test
class Vertex:
    def __init__(self, label):
        self._label = label

    def __repr__(self):
        return f"<Vertex: {self._label}>"


class Edge:
    def __init__(self, u, v, weight=None):
        self._u = u
        self._v = v
        self._weight = weight

    def __repr__(self):
        return f"<Edge: {self._u} -> {self._v} (weight={self._weight})>"


class Graph:
    def __init__(self, adj_map):
        self._adj_map = adj_map

    def get_adj_map(self):
        return self._adj_map


A = Vertex('A')
B = Vertex('B')
C = Vertex('C')
D = Vertex('D')
E = Vertex('E')
F = Vertex('F')

AB = Edge(A, B, 2)
AC = Edge(A, C, 4)
BD = Edge(B, D, 5)
CD = Edge(C, D, 9)
CE = Edge(C, E, 3)
DF = Edge(D, F, 2)
EF = Edge(E, F, 2)

adj_map = {
    A: {B: AB, C: AC},
    B: {A: AB, D: BD},
    C: {A: AC, D: CD, E: CE},
    D: {B: BD, C: CD, F: DF},
    E: {C: CE, F: EF},
    F: {D: DF, E: EF}
}

g = Graph(adj_map)
print(DFS(g, A))