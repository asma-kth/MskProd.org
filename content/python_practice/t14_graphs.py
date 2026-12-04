"""Practice 14: graphs."""
from . import Ex, PTopic

G2 = ('{"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F"], "D": ["B"], "E": ["B", "F"], "F": ["C", "E"]}')
G3 = ('{"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"], "D": ["B", "C", "F"], "E": ["C", "F"], "F": ["D", "E"]}')
G3_PICTURE = """```
A ── B
│    │
C ── D
│    │
E ── F
```"""

W = '{"A": {"B": 4, "C": 1}, "B": {"A": 4, "C": 2, "D": 5}, "C": {"A": 1, "B": 2, "D": 8}, "D": {"B": 5, "C": 8}}'

G2_PICTURE = """```
A ── B ── D
│    │
C    E
│    │
F ───┘
```"""

EXERCISES = [
    Ex("From edges to an adjacency list", "warm",
       """A graph can be stored as an adjacency list: a dictionary that maps each vertex to a list of its neighbours. Write `build_graph(edges)`, which takes a list of edges, each a pair of vertices, and returns the adjacency list. The graph is undirected, so every edge goes both ways. Sort each list of neighbours.

```
>>> build_graph([("A", "B"), ("A", "C"), ("B", "D")])
{'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A'], 'D': ['B']}
```""",
       '''def build_graph(edges):
    graph = {}
''',
       '''def build_graph(edges):
    graph = {}
    for a, b in edges:
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
        graph[b].append(a)
    for vertex in graph:
        graph[vertex].sort()
    return graph
''',
       [("Builds the example graph", 'call("build_graph", [("A", "B"), ("A", "C"), ("B", "D")]) == {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}'),
        ("Every edge goes both ways, and neighbours are sorted", 'call("build_graph", [("C", "A"), ("B", "A")]) == {"A": ["B", "C"], "B": ["A"], "C": ["A"]}'),
        ("No edges give an empty graph", 'call("build_graph", []) == {}')],
       hints=["Make an empty list for a vertex the first time you meet it: `if a not in graph: graph[a] = []`.",
              "For the edge `(a, b)`, add b to a's list and a to b's list."],
       wrong=['''def build_graph(edges):
    graph = {}
    for a, b in edges:
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []
        graph[a].append(b)
    for vertex in graph:
        graph[vertex].sort()
    return graph
'''],
       explain="Adding each edge only one way makes a directed graph, where you can go from A to B but not back."),

    Ex("An adjacency matrix", "warm",
       """A graph can also be stored as an adjacency matrix: a 2D list where row i, column j is 1 if an edge joins vertex i and vertex j, and 0 if not. Write `to_matrix(vertices, edges)`, where vertices is a list of names in order and the graph is undirected.

```
>>> to_matrix(["A", "B", "C"], [("A", "B"), ("B", "C")])
[[0, 1, 0], [1, 0, 1], [0, 1, 0]]
```""",
       '''def to_matrix(vertices, edges):
    n = len(vertices)
''',
       '''def to_matrix(vertices, edges):
    n = len(vertices)
    matrix = []
    for i in range(n):
        matrix.append([0] * n)
    for a, b in edges:
        i = vertices.index(a)
        j = vertices.index(b)
        matrix[i][j] = 1
        matrix[j][i] = 1
    return matrix
''',
       [("Builds the example matrix", 'call("to_matrix", ["A", "B", "C"], [("A", "B"), ("B", "C")]) == [[0, 1, 0], [1, 0, 1], [0, 1, 0]]'),
        ("No edges give a matrix of zeros", 'call("to_matrix", ["P", "Q"], []) == [[0, 0], [0, 0]]'),
        ("The matrix is symmetric", 'test("m = to_matrix([\'A\', \'B\', \'C\', \'D\'], [(\'D\', \'A\'), (\'B\', \'C\'), (\'C\', \'A\')])\\nresult = all(m[i][j] == m[j][i] for i in range(4) for j in range(4)) and m[0][3] == 1 and m[1][3] == 0") is True'),
        ("Every row is a separate list", 'test("m = to_matrix([\'A\', \'B\'], [])\\nm[0][1] = 5\\nresult = m[1][1]") == 0')],
       hints=["`vertices.index(a)` gives the row number of vertex a.",
              "Build each row as a new list inside a loop. `[[0] * n] * n` repeats one row n times, so changing one changes them all."],
       wrong=['''def to_matrix(vertices, edges):
    n = len(vertices)
    matrix = [[0] * n] * n
    for a, b in edges:
        i = vertices.index(a)
        j = vertices.index(b)
        matrix[i][j] = 1
        matrix[j][i] = 1
    return matrix
'''],
       explain="A matrix makes checking one edge instant, but it uses n squared places even when there are few edges. An adjacency list only stores the edges that exist."),

    Ex("Degrees", "warm",
       """The degree of a vertex is how many neighbours it has. Write two functions for an adjacency list:

- `degrees(graph)` returns a dictionary of each vertex's degree
- `most_connected(graph)` returns the vertex with the highest degree; if several tie, the one first in alphabetical order

```
>>> g = {"A": ["B", "C", "D"], "B": ["A"], "C": ["A", "D"], "D": ["A", "C"], "E": []}
>>> degrees(g)
{'A': 3, 'B': 1, 'C': 2, 'D': 2, 'E': 0}
```""",
       '''def degrees(graph):
    pass


def most_connected(graph):
    pass
''',
       '''def degrees(graph):
    result = {}
    for vertex in graph:
        result[vertex] = len(graph[vertex])
    return result


def most_connected(graph):
    best = None
    for vertex in sorted(graph):
        if best is None or len(graph[vertex]) > len(graph[best]):
            best = vertex
    return best
''',
       [("degrees of the example graph", 'call("degrees", {"A": ["B", "C", "D"], "B": ["A"], "C": ["A", "D"], "D": ["A", "C"], "E": []}) == {"A": 3, "B": 1, "C": 2, "D": 2, "E": 0}'),
        ("A is the most connected", 'call("most_connected", {"A": ["B", "C", "D"], "B": ["A"], "C": ["A", "D"], "D": ["A", "C"], "E": []}) == "A"'),
        ("A tie goes to the first in alphabetical order", 'call("most_connected", {"Y": ["X"], "X": ["Y"]}) == "X" and call("most_connected", {"P": ["R"], "Q": ["R", "S"], "R": ["P", "Q"], "S": ["Q"]}) == "Q"'),
        ("An empty graph has no degrees", 'call("degrees", {}) == {}')],
       hints=["A vertex's degree is `len(graph[vertex])`.",
              "Loop through `sorted(graph)` and only change the best when you find a strictly bigger degree, so ties keep the earlier name."],
       wrong=['''def degrees(graph):
    result = {}
    for vertex in graph:
        result[vertex] = len(graph[vertex])
    return result


def most_connected(graph):
    best = None
    for vertex in graph:
        if best is None or len(graph[vertex]) > len(graph[best]):
            best = vertex
    return best
'''],
       explain="Looping through the dictionary visits vertices in the order they were added, so ties would depend on how the graph was typed in. Sorting first makes the answer certain."),

    Ex("Depth first traversal", "core",
       """Write a recursive function `dfs(graph, start, visited=None)` that returns the vertices in the order a depth first traversal visits them. Visit start; then, for each neighbour in the order listed, visit it in the same way if it has not been visited yet.

""" + G2_PICTURE + """

```
>>> g = """ + G2 + """
>>> dfs(g, "A")
['A', 'B', 'D', 'E', 'F', 'C']
```""",
       '''def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
''',
       '''def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited
''',
       [("From A: A, B, D, E, F, C", 'call("dfs", ' + G2 + ', "A") == ["A", "B", "D", "E", "F", "C"]'),
        ("From F: F, C, A, B, D, E", 'call("dfs", ' + G2 + ', "F") == ["F", "C", "A", "B", "D", "E"]'),
        ("Only reaches the vertices joined to the start", 'call("dfs", {"A": ["B"], "B": ["A"], "C": []}, "A") == ["A", "B"] and call("dfs", {"A": ["B"], "B": ["A"], "C": []}, "C") == ["C"]')],
       hints=["Add start to `visited` first, so a cycle cannot bring you back to it.",
              "Pass the same `visited` list into each recursive call, then return it at the end."],
       wrong=['''def dfs(graph, start, visited=[]):
    visited.append(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited
'''],
       explain="Writing `visited=[]` in the def line looks simpler, but Python makes that list once and keeps it, so the second traversal starts with everything from the first already visited. `None` and a fresh list avoid that trap."),

    Ex("Breadth first traversal", "core",
       """Write `bfs(graph, start)`, which returns the vertices in the order a breadth first traversal visits them. Use a queue: put start in it and mark it visited; then, until the queue is empty, take the front vertex and add each neighbour that has not been visited to the back of the queue, marking it visited as you add it.

""" + G2_PICTURE + """

```
>>> g = """ + G2 + """
>>> bfs(g, "A")
['A', 'B', 'C', 'D', 'E', 'F']
```""",
       '''def bfs(graph, start):
    visited = [start]
    queue = [start]
''',
       '''def bfs(graph, start):
    visited = [start]
    queue = [start]
    while len(queue) > 0:
        vertex = queue.pop(0)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)
    return visited
''',
       [("From A: A, B, C, D, E, F", 'call("bfs", ' + G2 + ', "A") == ["A", "B", "C", "D", "E", "F"]'),
        ("From F: F, C, E, A, B, D", 'call("bfs", ' + G2 + ', "F") == ["F", "C", "E", "A", "B", "D"]'),
        ("Only reaches the vertices joined to the start", 'call("bfs", {"A": ["B"], "B": ["A"], "C": []}, "A") == ["A", "B"]'),
        ("Copes with a vertex on its own", 'call("bfs", {"Z": []}, "Z") == ["Z"]')],
       hints=["`queue.pop(0)` takes the vertex at the front of the queue.",
              "The visited list is also the answer: vertices are added to it in the order they are found."],
       wrong=['''def bfs(graph, start):
    visited = [start]
    stack = [start]
    while len(stack) > 0:
        vertex = stack.pop()
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.append(neighbour)
                stack.append(neighbour)
    return visited
'''],
       explain="Breadth first visits everything one edge away, then two edges away, and so on, which is why it finds routes with the fewest edges."),

    Ex("Count the pieces", "core",
       """A graph can be in several separate pieces, called connected components. Write `count_components(graph)`, which returns how many there are. Go through the vertices; each time you meet one that has not been visited, that is a new piece: count it, then visit everything joined to it.

```
>>> count_components({"A": ["B"], "B": ["A"], "C": ["D"], "D": ["C"], "E": []})
3
```""",
       '''def count_components(graph):
    visited = []
    count = 0
''',
       '''def count_components(graph):
    visited = []
    count = 0
    for vertex in graph:
        if vertex not in visited:
            count += 1
            visited.append(vertex)
            stack = [vertex]
            while len(stack) > 0:
                current = stack.pop()
                for neighbour in graph[current]:
                    if neighbour not in visited:
                        visited.append(neighbour)
                        stack.append(neighbour)
    return count
''',
       [("The example graph has 3 pieces", 'call("count_components", {"A": ["B"], "B": ["A"], "C": ["D"], "D": ["C"], "E": []}) == 3'),
        ("A connected graph is 1 piece", 'call("count_components", ' + G2 + ') == 1'),
        ("Vertices with no edges are a piece each; an empty graph has none", 'call("count_components", {"P": [], "Q": [], "R": [], "S": []}) == 4 and call("count_components", {}) == 0'),
        ("A long chain typed in a jumbled order is still 1 piece", 'call("count_components", {"C": ["B", "D"], "A": ["B"], "E": ["D"], "B": ["A", "C"], "D": ["C", "E"]}) == 1')],
       hints=["The inner part is a traversal, with a stack or a queue, from the new vertex.",
              "Mark vertices visited across the whole function, so the outer loop skips pieces already counted."],
       explain="Counting pieces answers questions such as whether every computer on a network can reach every other, or how many separate islands are on a map."),

    Ex("Fewest hops", "core",
       """Write `shortest_path(graph, start, goal)`, which returns a list of the vertices on a route from start to goal with the fewest edges, or `None` if there is no route.

Use a breadth first search, and keep a dictionary `parent` that records the vertex each one was found from. When you reach the goal, follow the parents back to the start and reverse the list.

""" + G3_PICTURE + """

```
>>> g = """ + G3 + """
>>> shortest_path(g, "A", "F")
['A', 'B', 'D', 'F']
```""",
       '''def shortest_path(graph, start, goal):
    parent = {start: None}
    queue = [start]
''',
       '''def shortest_path(graph, start, goal):
    parent = {start: None}
    queue = [start]
    while len(queue) > 0:
        current = queue.pop(0)
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path
        for neighbour in graph[current]:
            if neighbour not in parent:
                parent[neighbour] = current
                queue.append(neighbour)
    return None
''',
       [("A to F takes 3 edges", 'test("g = ' + G3.replace('"', "'") + '\\np = shortest_path(g, \'A\', \'F\')\\nresult = (p[0], p[-1], len(p), all(p[i + 1] in g[p[i]] for i in range(len(p) - 1)))") == ("A", "F", 4, True)'),
        ("B to E takes 3 edges", 'test("g = ' + G3.replace('"', "'") + '\\np = shortest_path(g, \'B\', \'E\')\\nresult = (p[0], p[-1], len(p), all(p[i + 1] in g[p[i]] for i in range(len(p) - 1)))") == ("B", "E", 4, True)'),
        ("From a vertex to itself is just that vertex", 'call("shortest_path", ' + G3 + ', "C", "C") == ["C"]'),
        ("No route gives None", 'call("shortest_path", {"A": ["B"], "B": ["A"], "C": []}, "A", "C") is None')],
       hints=["When you find a new neighbour, record where it came from: `parent[neighbour] = current`.",
              "To rebuild the route, start at the goal and step to `parent[...]` until you reach `None`."],
       explain="Breadth first search reaches each vertex first by a route with the fewest edges, so the parents always lead back along a shortest route."),

    Ex("Escape the maze", "challenge",
       """A maze is a list of strings: `#` is a wall, `.` is open floor, `S` is the start and `E` is the exit. You can move up, down, left or right. Write `maze_steps(grid)`, which returns the fewest moves from S to E, or `-1` if E cannot be reached.

```
>>> maze_steps(["S.#.",
...             ".##.",
...             "...E"])
5
```

Treat each square as a vertex and use a breadth first search, storing each square as a `(row, column)` pair. A dictionary of distances doubles as the visited list.""",
       '''def maze_steps(grid):
    rows = len(grid)
    cols = len(grid[0])
''',
       '''def maze_steps(grid):
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
    distance = {start: 0}
    queue = [start]
    while len(queue) > 0:
        r, c = queue.pop(0)
        if grid[r][c] == "E":
            return distance[(r, c)]
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in distance:
                distance[(nr, nc)] = distance[(r, c)] + 1
                queue.append((nr, nc))
    return -1
''',
       [("The example maze takes 5 moves", 'call("maze_steps", ["S.#.", ".##.", "...E"]) == 5'),
        ("A winding maze takes 11 moves", 'call("maze_steps", ["S.#....", ".##.##.", "...#...", ".#...#E"]) == 11'),
        ("Next door takes 1 move; a walled off exit gives `-1`", 'call("maze_steps", ["SE"]) == 1 and call("maze_steps", ["S#E"]) == -1 and call("maze_steps", ["S.", "##", ".E"]) == -1'),
        ("Quick on a big open room, 30 by 30", 'call("maze_steps", ["S" + "." * 29] + ["." * 30] * 28 + ["." * 29 + "E"]) == 58')],
       hints=["The four moves are the changes `(1, 0)`, `(-1, 0)`, `(0, 1)` and `(0, -1)` to the row and column.",
              "Before you step onto a square, check it is inside the grid, is not a wall and has no distance yet."],
       wrong=['''def maze_steps(grid):
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)

    def explore(r, c, seen):
        if grid[r][c] == "E":
            return 0
        best = -1
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in seen:
                steps = explore(nr, nc, seen | {(nr, nc)})
                if steps != -1 and (best == -1 or steps + 1 < best):
                    best = steps + 1
        return best

    return explore(start[0], start[1], {start})
'''],
       explain="Trying every possible route works on a small maze, but the number of routes grows explosively, and the open room would take longer than the age of the universe. Breadth first search visits each square once."),

    Ex("Dijkstra's algorithm", "challenge",
       """In a weighted graph each edge has a cost, stored as a dictionary of dictionaries: `graph["A"]["B"]` is the cost from A to B. Write `dijkstra(graph, start)`, which returns a dictionary of the cheapest total cost from start to every vertex it can reach.

Keep a dictionary of the best distances found so far, starting with `{start: 0}`, and a set of finished vertices. Repeatedly take the unfinished vertex with the smallest distance, finish it, and see whether going through it gives any neighbour a cheaper distance. Stop when every vertex reached is finished.

```
>>> w = """ + W + """
>>> dijkstra(w, "A")
{'A': 0, 'B': 3, 'C': 1, 'D': 8}
```""",
       '''def dijkstra(graph, start):
    distance = {start: 0}
    finished = set()
''',
       '''def dijkstra(graph, start):
    distance = {start: 0}
    finished = set()
    while True:
        current = None
        for vertex in distance:
            if vertex not in finished and (current is None or distance[vertex] < distance[current]):
                current = vertex
        if current is None:
            return distance
        finished.add(current)
        for neighbour in graph[current]:
            new = distance[current] + graph[current][neighbour]
            if neighbour not in distance or new < distance[neighbour]:
                distance[neighbour] = new
''',
       [("From A: B costs 3 by going through C", 'call("dijkstra", ' + W + ', "A") == {"A": 0, "B": 3, "C": 1, "D": 8}'),
        ("From D: C costs 7 and A costs 8", 'call("dijkstra", ' + W + ', "D") == {"D": 0, "B": 5, "C": 7, "A": 8}'),
        ("Vertices that cannot be reached are left out", 'call("dijkstra", {"A": {"B": 2}, "B": {"A": 2}, "C": {}}, "A") == {"A": 0, "B": 2}'),
        ("One way edges are followed only forwards", 'call("dijkstra", {"A": {"B": 1}, "B": {}}, "B") == {"B": 0} and call("dijkstra", {"A": {"B": 1}, "B": {}}, "A") == {"A": 0, "B": 1}')],
       hints=["To find the next vertex, loop through `distance` and keep the unfinished one with the smallest value.",
              "Update a neighbour if it has no distance yet, or if the new route is cheaper than its old one."],
       wrong=['''def dijkstra(graph, start):
    distance = {start: 0}
    finished = set()
    while True:
        current = None
        for vertex in distance:
            if vertex not in finished and (current is None or distance[vertex] < distance[current]):
                current = vertex
        if current is None:
            return distance
        finished.add(current)
        for neighbour in graph[current]:
            if neighbour not in distance:
                distance[neighbour] = distance[current] + graph[current][neighbour]
'''],
       explain="Keeping the first distance found would give B a cost of 4, the direct road. The cheaper route through C only appears later, so distances must be improved whenever a better route turns up."),

    Ex("Order the tasks", "challenge",
       """Some tasks must wait for others: you put your socks on before your shoes. `needs` is a dictionary mapping each task to the list of tasks that must be done first, and every task is a key. Write `task_order(needs)`, which returns all the tasks in an order that respects every need. When several tasks are ready at once, take them in alphabetical order. If the needs go round in a circle, no order exists: return `None`.

Count how many unfinished needs each task is waiting for. Keep a list of the ready tasks, those waiting for none, in alphabetical order. Repeatedly do the first ready task, then knock one off the count of every task that needed it; a task whose count reaches 0 becomes ready.

```
>>> task_order({"shoes": ["socks"], "socks": [], "hat": []})
['hat', 'socks', 'shoes']
```""",
       '''def task_order(needs):
    waiting = {}
    for task in needs:
        waiting[task] = len(needs[task])
''',
       '''def task_order(needs):
    waiting = {}
    for task in needs:
        waiting[task] = len(needs[task])
    ready = []
    for task in needs:
        if waiting[task] == 0:
            ready.append(task)
    ready.sort()
    order = []
    while len(ready) > 0:
        task = ready.pop(0)
        order.append(task)
        for other in needs:
            if task in needs[other]:
                waiting[other] -= 1
                if waiting[other] == 0:
                    ready.append(other)
        ready.sort()
    if len(order) < len(needs):
        return None
    return order
''',
       [("Getting dressed", 'call("task_order", {"socks": [], "shoes": ["socks", "trousers"], "trousers": [], "belt": ["trousers"], "shirt": [], "tie": ["shirt"], "jacket": ["shirt", "tie"]}) == ["shirt", "socks", "tie", "jacket", "trousers", "belt", "shoes"]'),
        ("Tasks with no needs come out in alphabetical order", 'call("task_order", {"c": [], "a": [], "b": []}) == ["a", "b", "c"]'),
        ("A chain of needs", 'call("task_order", {"bake": ["mix"], "mix": ["weigh"], "weigh": [], "eat": ["bake"]}) == ["weigh", "mix", "bake", "eat"]'),
        ("Needs in a circle give None", 'call("task_order", {"a": ["b"], "b": ["a"]}) is None and call("task_order", {"x": [], "a": ["c"], "b": ["a"], "c": ["b"]}) is None'),
        ("No tasks give an empty order", 'call("task_order", {}) == []')],
       hints=["After doing a task, loop through every other task and check whether it was in that task's list of needs.",
              "If the ready list runs out before every task is done, the rest are stuck in a circle."],
       explain="This is a topological sort, Kahn's algorithm. Build tools use it to compile files in the right order, and spreadsheets use it to work out cells that depend on other cells."),
]

# A check that a two colouring is complete and that no edge joins two vertices of the same colour.
TWO = "(lambda g, c: c is not None and set(c) == set(g) and all(c[a] in (0, 1) and c[a] != c[b] for a in g for b in g[a]))"
SQUARE = '{"A": ["B", "D"], "B": ["A", "C"], "C": ["B", "D"], "D": ["A", "C"]}'
PIECES = '{"A": ["B"], "B": ["A"], "C": ["D"], "D": ["C"], "E": []}'
M2 = ('{"A": {"B": 1, "C": 3, "E": 10}, "B": {"A": 1, "C": 2, "E": 9}, "C": {"A": 3, "B": 2, "D": 7}, '
      '"D": {"C": 7, "E": 4}, "E": {"A": 10, "B": 9, "D": 4}}')
FRIENDS = '{"Ali": ["Bea", "Cal"], "Bea": ["Ali", "Dev"], "Cal": ["Ali", "Dev", "Eve"], "Dev": ["Bea", "Cal"], "Eve": ["Cal"]}'
STREETS = '{"A": ["B"], "B": ["C"], "C": ["A"], "D": ["A"]}'

EXERCISES += [
    Ex("From a matrix to a list", "core",
       """Write `matrix_to_list(vertices, matrix)`, which turns an adjacency matrix into an adjacency list. Row i, column j is 1 if there is an edge from vertex i to vertex j. List each vertex's neighbours in the same order as `vertices`, and give a vertex with no edges an empty list.

```
>>> matrix_to_list(["A", "B", "C"], [[0, 1, 1], [1, 0, 0], [1, 0, 0]])
{'A': ['B', 'C'], 'B': ['A'], 'C': ['A']}
```""",
       '''def matrix_to_list(vertices, matrix):
    graph = {}
''',
       '''def matrix_to_list(vertices, matrix):
    graph = {}
    for i in range(len(vertices)):
        graph[vertices[i]] = []
        for j in range(len(vertices)):
            if matrix[i][j] == 1:
                graph[vertices[i]].append(vertices[j])
    return graph
''',
       [("Converts the example", 'call("matrix_to_list", ["A", "B", "C"], [[0, 1, 1], [1, 0, 0], [1, 0, 0]]) == {"A": ["B", "C"], "B": ["A"], "C": ["A"]}'),
        ("Follows the direction of one way edges", 'call("matrix_to_list", ["P", "Q", "R"], [[0, 1, 0], [0, 0, 1], [0, 0, 0]]) == {"P": ["Q"], "Q": ["R"], "R": []}'),
        ("Neighbours come in the order of the vertices", 'call("matrix_to_list", ["D", "B", "C"], [[0, 1, 1], [1, 0, 1], [1, 1, 0]]) == {"D": ["B", "C"], "B": ["D", "C"], "C": ["D", "B"]}'),
        ("No vertices give an empty dictionary", 'call("matrix_to_list", [], []) == {}')],
       hints=["Loop through the rows with i and the columns with j; `matrix[i][j] == 1` means an edge from `vertices[i]` to `vertices[j]`.",
              "Make each vertex's empty list before looking along its row, so vertices with no edges still appear."],
       wrong=['''def matrix_to_list(vertices, matrix):
    graph = {}
    for i in range(len(vertices)):
        graph[vertices[i]] = []
        for j in range(len(vertices)):
            if matrix[j][i] == 1:
                graph[vertices[i]].append(vertices[j])
    return graph
'''],
       explain="Reading `matrix[j][i]` swaps the direction of every edge. For an undirected graph the matrix is symmetric, so the mistake only shows up on one way edges."),

    Ex("In and out degrees", "core",
       """In a directed graph each edge goes one way: `graph["A"]` lists the vertices you can go to from A. A vertex's out degree is how many edges leave it, and its in degree is how many arrive. Write `in_out(graph)`, which returns a dictionary mapping each vertex to a tuple `(in degree, out degree)`. Every vertex is a key of graph.

```
>>> in_out({"A": ["B", "C"], "B": ["C"], "C": []})
{'A': (0, 2), 'B': (1, 1), 'C': (2, 0)}
```""",
       '''def in_out(graph):
    pass
''',
       '''def in_out(graph):
    into = {}
    for vertex in graph:
        into[vertex] = 0
    for vertex in graph:
        for neighbour in graph[vertex]:
            into[neighbour] += 1
    result = {}
    for vertex in graph:
        result[vertex] = (into[vertex], len(graph[vertex]))
    return result
''',
       [("The example", 'call("in_out", {"A": ["B", "C"], "B": ["C"], "C": []}) == {"A": (0, 2), "B": (1, 1), "C": (2, 0)}'),
        ("Round a loop every vertex has one in and one out", 'call("in_out", {"A": ["B"], "B": ["C"], "C": ["A"]}) == {"A": (1, 1), "B": (1, 1), "C": (1, 1)}'),
        ("A vertex on its own has (0, 0)", 'call("in_out", {"A": ["B"], "B": [], "Z": []})["Z"] == (0, 0)'),
        ("An edge from a vertex to itself counts both ways", 'call("in_out", {"A": ["A", "B"], "B": []}) == {"A": (1, 2), "B": (1, 0)}')],
       hints=["The out degree is just the length of the vertex's list.",
              "For the in degree, start every count at 0, then add 1 to `into[neighbour]` for every edge."],
       wrong=['''def in_out(graph):
    into = {}
    for vertex in graph:
        into[vertex] = 0
    for vertex in graph:
        for neighbour in graph[vertex]:
            into[neighbour] += 1
    result = {}
    for vertex in graph:
        result[vertex] = (len(graph[vertex]), into[vertex])
    return result
'''],
       explain="A vertex with in degree 0 is a source, where a route can only start; one with out degree 0 is a sink, where every route ends. Web search ranks pages partly by the links coming in."),

    Ex("Can you get there?", "core",
       """A directed graph shows one way streets. Write `can_reach(graph, start, goal)`, which returns `True` if you can drive from start to goal following the direction of the edges. Streets can go round in loops, so keep track of the vertices already visited.

```
>>> streets = """ + STREETS + """
>>> can_reach(streets, "A", "C"), can_reach(streets, "A", "D")
(True, False)
```""",
       '''def can_reach(graph, start, goal):
    visited = set()
''',
       '''def can_reach(graph, start, goal):
    visited = set()
    stack = [start]
    while len(stack) > 0:
        vertex = stack.pop()
        if vertex == goal:
            return True
        if vertex not in visited:
            visited.add(vertex)
            for neighbour in graph[vertex]:
                stack.append(neighbour)
    return False
''',
       [("A to C round the loop: True", 'call("can_reach", ' + STREETS + ', "A", "C") is True'),
        ("A to D against the one way edge: False", 'call("can_reach", ' + STREETS + ', "A", "D") is False'),
        ("D can reach everything", 'all(call("can_reach", ' + STREETS + ', "D", v) for v in "ABC")'),
        ("A vertex can reach itself", 'call("can_reach", {"A": []}, "A", "A") is True'),
        ("A loop with no way out does not go on for ever", 'call("can_reach", {"A": ["B"], "B": ["A"], "C": []}, "A", "C") is False')],
       hints=["Keep a stack of vertices to visit, starting with start. Pop one, check it, and push its neighbours.",
              "Skip a vertex you have already visited, or a loop would keep you going round."],
       wrong=['''def can_reach(graph, start, goal):
    visited = set()
    stack = [start]
    while len(stack) > 0:
        vertex = stack.pop()
        if vertex == goal:
            return True
        if vertex not in visited:
            visited.add(vertex)
            for other in graph:
                if vertex in graph[other] or other in graph[vertex]:
                    stack.append(other)
    return False
'''],
       explain="Following edges backwards as well treats every street as two way, so A could reach D. Sat navs answer this question for real road maps with one way streets."),

    Ex("Every edge once", "core",
       """In an undirected adjacency list every edge appears twice: B is in A's list and A is in B's. Write `edge_list(graph)`, which returns each edge once, as a tuple with its vertex names in alphabetical order, in a sorted list.

```
>>> edge_list({"A": ["B", "C"], "B": ["A"], "C": ["A"]})
[('A', 'B'), ('A', 'C')]
```""",
       '''def edge_list(graph):
    edges = []
''',
       '''def edge_list(graph):
    edges = []
    for a in graph:
        for b in graph[a]:
            if a < b:
                edges.append((a, b))
    edges.sort()
    return edges
''',
       [("The example", 'call("edge_list", {"A": ["B", "C"], "B": ["A"], "C": ["A"]}) == [("A", "B"), ("A", "C")]'),
        ("The ladder graph has 7 edges", 'call("edge_list", ' + G3 + ') == [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("C", "E"), ("D", "F"), ("E", "F")]'),
        ("Half as many edges as entries in the lists", 'len(call("edge_list", ' + G2 + ')) == 6'),
        ("No vertices, or no edges, give []", 'call("edge_list", {}) == [] and call("edge_list", {"A": []}) == []')],
       hints=["Each edge appears as (a, b) and as (b, a). Keep only the one where `a < b`.",
              "Sort the list at the end: tuples sort by their first item, then their second."],
       wrong=['''def edge_list(graph):
    edges = []
    for a in graph:
        for b in graph[a]:
            edges.append((min(a, b), max(a, b)))
    edges.sort()
    return edges
'''],
       explain="Putting each pair in order is not enough on its own: every edge would still be listed twice. A list of edges is a third way to store a graph, and Kruskal's algorithm works from one."),

    Ex("Friends of friends", "core",
       """A social network is an undirected graph of friends. Write `suggest(graph, person)`, which returns a sorted list of friends of friends: people joined to one of person's friends who are not person and not already their friend. List each once.

```
>>> g = """ + FRIENDS + """
>>> suggest(g, "Ali")
['Dev', 'Eve']
```""",
       '''def suggest(graph, person):
    found = set()
''',
       '''def suggest(graph, person):
    found = set()
    for friend in graph[person]:
        for other in graph[friend]:
            if other != person and other not in graph[person]:
                found.add(other)
    return sorted(found)
''',
       [("Ali: Dev and Eve, with Dev listed once", 'call("suggest", ' + FRIENDS + ', "Ali") == ["Dev", "Eve"]'),
        ("Eve: Ali and Dev", 'call("suggest", ' + FRIENDS + ', "Eve") == ["Ali", "Dev"]'),
        ("People who are already friends are left out", 'call("suggest", {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B", "D"], "D": ["C"]}, "A") == ["D"]'),
        ("Someone with no friends gets no suggestions", 'call("suggest", {"A": [], "B": ["C"], "C": ["B"]}, "A") == []')],
       hints=["Two loops: through person's friends, then through each friend's friends.",
              "A set stops anyone being added twice; turn it into a sorted list at the end."],
       wrong=['''def suggest(graph, person):
    found = set()
    for friend in graph[person]:
        for other in graph[friend]:
            if other != person:
                found.add(other)
    return sorted(found)
'''],
       explain="Without the check, friends who know each other suggest each other. These are the vertices exactly two edges away, which a breadth first search would find on its second level."),

    Ex("Spot a cycle", "stretch",
       """In a directed graph a cycle is a route that follows the edges and comes back to where it started. Write `has_cycle(graph)`. A visited set is not enough: in a diamond, where A leads to B and C and both lead to D, you reach D twice without any cycle.

Use a depth first search that gives each vertex one of three states: new, active while it is on the current route, and done once all its neighbours are finished. Meeting an active vertex again means you have gone round a cycle; meeting a done one does not.""",
       '''def has_cycle(graph):
    state = {}
    for vertex in graph:
        state[vertex] = "new"
''',
       '''def has_cycle(graph):
    state = {}
    for vertex in graph:
        state[vertex] = "new"

    def visit(vertex):
        state[vertex] = "active"
        for neighbour in graph[vertex]:
            if state[neighbour] == "active":
                return True
            if state[neighbour] == "new" and visit(neighbour):
                return True
        state[vertex] = "done"
        return False

    for vertex in graph:
        if state[vertex] == "new" and visit(vertex):
            return True
    return False
''',
       [("A chain has no cycle", 'call("has_cycle", {"A": ["B"], "B": ["C"], "C": []}) is False'),
        ("A diamond has no cycle", 'call("has_cycle", {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}) is False'),
        ("A route back to the start is a cycle", 'call("has_cycle", {"A": ["B"], "B": ["C"], "C": ["A"]}) is True'),
        ("An edge from a vertex to itself is a cycle", 'call("has_cycle", {"A": ["A"]}) is True'),
        ("A cycle in a separate piece is still found", 'call("has_cycle", {"A": ["B"], "B": [], "C": ["D"], "D": ["E"], "E": ["C"]}) is True')],
       hints=["Mark a vertex active when you arrive, search its neighbours, then mark it done as you leave.",
              "Start a search from every vertex that is still new, so separate pieces are checked too."],
       wrong=['''def has_cycle(graph):
    visited = set()

    def visit(vertex):
        visited.add(vertex)
        for neighbour in graph[vertex]:
            if neighbour in visited:
                return True
            if visit(neighbour):
                return True
        return False

    for vertex in graph:
        if vertex not in visited and visit(vertex):
            return True
    return False
'''],
       explain="With only a visited set the diamond looks like a cycle, because D is reached a second time by a different route. Spreadsheets use this check to refuse formulas that depend on themselves."),

    Ex("Dijkstra with the route", "stretch",
       """Extend Dijkstra's algorithm to find the route as well as its cost. Write `cheapest_route(graph, start, goal)` for a weighted graph stored as a dictionary of dictionaries. Return a tuple of the cheapest cost and the list of vertices on that route, or `None` if goal cannot be reached.

Keep a dictionary `parent`. Whenever a vertex's distance improves, record the vertex you came from. When you finish goal, follow the parents back to start.

```
>>> w = """ + W + """
>>> cheapest_route(w, "A", "D")
(8, ['A', 'C', 'B', 'D'])
```""",
       '''def cheapest_route(graph, start, goal):
    distance = {start: 0}
    parent = {start: None}
    finished = set()
''',
       '''def cheapest_route(graph, start, goal):
    distance = {start: 0}
    parent = {start: None}
    finished = set()
    while True:
        current = None
        for vertex in distance:
            if vertex not in finished and (current is None or distance[vertex] < distance[current]):
                current = vertex
        if current is None:
            return None
        if current == goal:
            route = []
            while current is not None:
                route.append(current)
                current = parent[current]
            route.reverse()
            return (distance[goal], route)
        finished.add(current)
        for neighbour in graph[current]:
            new = distance[current] + graph[current][neighbour]
            if neighbour not in distance or new < distance[neighbour]:
                distance[neighbour] = new
                parent[neighbour] = current
''',
       [("A to D costs 8 through C and B", 'call("cheapest_route", ' + W + ', "A", "D") == (8, ["A", "C", "B", "D"])'),
        ("D to A costs 8 through B and C", 'call("cheapest_route", ' + W + ', "D", "A") == (8, ["D", "B", "C", "A"])'),
        ("Many cheap roads beat one dear one", 'call("cheapest_route", {"S": {"A": 1, "T": 10}, "A": {"B": 1}, "B": {"C": 1}, "C": {"T": 1}, "T": {}}, "S", "T") == (4, ["S", "A", "B", "C", "T"])'),
        ("Going nowhere costs 0", 'call("cheapest_route", ' + W + ', "B", "B") == (0, ["B"])'),
        ("No route gives None", 'call("cheapest_route", {"A": {"B": 2}, "B": {}, "C": {}}, "A", "C") is None')],
       hints=["Set `parent[neighbour] = current` in the same place as you improve `distance[neighbour]`.",
              "To build the route, start at goal and keep stepping to the parent until you reach `None`, then reverse the list."],
       wrong=['''def cheapest_route(graph, start, goal):
    distance = {start: 0}
    parent = {start: None}
    finished = set()
    while True:
        current = None
        for vertex in distance:
            if vertex not in finished and (current is None or distance[vertex] < distance[current]):
                current = vertex
        if current is None:
            return None
        if current == goal:
            route = []
            while current is not None:
                route.append(current)
                current = parent[current]
            route.reverse()
            return (distance[goal], route)
        finished.add(current)
        for neighbour in graph[current]:
            new = distance[current] + graph[current][neighbour]
            if neighbour not in distance:
                parent[neighbour] = current
            if neighbour not in distance or new < distance[neighbour]:
                distance[neighbour] = new
'''],
       explain="If the parent is only set the first time a vertex is reached, the cost is right but the route is the first one found, A, C, D, which really costs 9. Sat navs store parents in the same way to read the route back."),

    Ex("Two colours", "stretch",
       """A graph is bipartite if its vertices can be coloured 0 and 1 so that every edge joins two different colours, like students and the clubs they belong to. Write `two_colour(graph)` for an undirected graph. Return a dictionary giving every vertex a colour, 0 or 1, so that no edge joins two vertices of the same colour, or `None` if that cannot be done.

Give a vertex colour 0, then search outwards, giving each new neighbour the other colour. A neighbour that already has the same colour means it cannot be done. The graph may be in several pieces.""",
       '''def two_colour(graph):
    colour = {}
''',
       '''def two_colour(graph):
    colour = {}
    for start in graph:
        if start in colour:
            continue
        colour[start] = 0
        queue = [start]
        while len(queue) > 0:
            vertex = queue.pop(0)
            for neighbour in graph[vertex]:
                if neighbour not in colour:
                    colour[neighbour] = 1 - colour[vertex]
                    queue.append(neighbour)
                elif colour[neighbour] == colour[vertex]:
                    return None
    return colour
''',
       [("A square can be two coloured", TWO + '(' + SQUARE + ', call("two_colour", ' + SQUARE + '))'),
        ("A triangle cannot", 'call("two_colour", {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}) is None'),
        ("The ladder graph can be two coloured", TWO + '(' + G3 + ', call("two_colour", ' + G3 + '))'),
        ("Every piece is coloured", TWO + '(' + PIECES + ', call("two_colour", ' + PIECES + '))'),
        ("An odd loop in a second piece is still found", 'call("two_colour", {"A": ["B"], "B": ["A"], "C": ["D", "E"], "D": ["C", "E"], "E": ["C", "D"]}) is None')],
       hints=["`1 - colour[vertex]` turns 0 into 1 and 1 into 0.",
              "Loop over every vertex and start a new search from any that has no colour yet, so every piece is coloured."],
       wrong=['''def two_colour(graph):
    colour = {}
    for start in graph:
        colour[start] = 0
        queue = [start]
        while len(queue) > 0:
            vertex = queue.pop(0)
            for neighbour in graph[vertex]:
                if neighbour not in colour:
                    colour[neighbour] = 1 - colour[vertex]
                    queue.append(neighbour)
                elif colour[neighbour] == colour[vertex]:
                    return None
        return colour
'''],
       explain="Returning after the first search colours only one piece. A graph is bipartite exactly when it has no loop of odd length, which is why the triangle fails and the square does not."),

    Ex("Minimum spanning tree", "stretch",
       """A minimum spanning tree joins every vertex of a weighted undirected graph using the edges with the smallest possible total: the least cable to connect every building, say. Write `prim(graph)` using Prim's algorithm. Start with a tree holding just the alphabetically first vertex. Repeatedly add the cheapest edge that joins a vertex in the tree to one outside it, until every vertex is in.

Return a tuple of the total cost and a sorted list of the edges used, each with its vertex names in alphabetical order, or `None` if the graph is in more than one piece.

```
>>> w = """ + W + """
>>> prim(w)
(8, [('A', 'C'), ('B', 'C'), ('B', 'D')])
```""",
       '''def prim(graph):
    in_tree = {min(graph)}
    edges = []
    total = 0
''',
       '''def prim(graph):
    in_tree = {min(graph)}
    edges = []
    total = 0
    while len(in_tree) < len(graph):
        best = None
        for a in in_tree:
            for b in graph[a]:
                if b not in in_tree and (best is None or graph[a][b] < best[2]):
                    best = (a, b, graph[a][b])
        if best is None:
            return None
        a, b, cost = best
        in_tree.add(b)
        total += cost
        edges.append((min(a, b), max(a, b)))
    edges.sort()
    return (total, edges)
''',
       [("The example: a total of 8", 'call("prim", ' + W + ') == (8, [("A", "C"), ("B", "C"), ("B", "D")])'),
        ("Never takes an edge that would close a loop", 'call("prim", ' + M2 + ') == (14, [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E")])'),
        ("A graph in two pieces gives None", 'call("prim", {"A": {"B": 1}, "B": {"A": 1}, "C": {}}) is None'),
        ("One vertex needs no edges", 'call("prim", {"A": {}}) == (0, [])')],
       hints=["Each round, look at every edge from a vertex in the tree to a vertex outside it, and keep the cheapest.",
              "If a round finds no such edge but some vertices are still outside, the graph is in pieces."],
       wrong=['''def prim(graph):
    every = []
    for a in graph:
        for b in graph[a]:
            if a < b:
                every.append((graph[a][b], a, b))
    every.sort()
    chosen = every[:len(graph) - 1]
    total = 0
    edges = []
    for cost, a, b in chosen:
        total += cost
        edges.append((a, b))
    edges.sort()
    return (total, edges)
'''],
       explain="Taking the cheapest edges overall can close a loop: A to B, B to C and A to C cost 1, 2 and 3 but join only three vertices. Prim's algorithm grows one tree, so it never makes a loop."),

    Ex("Word ladder", "stretch",
       """A word ladder turns one word into another by changing one letter at a time, where every word on the way must be in a given list: cold, cord, card, ward, warm. Write `ladder(start, goal, words)`, which returns the number of words in the shortest ladder, counting start and goal, or 0 if there is none. start need not be in words, but goal and every word in between must be.

Think of each word as a vertex, joined to the words that differ from it in one letter, and use a breadth first search.""",
       '''def ladder(start, goal, words):
    pass
''',
       '''def ladder(start, goal, words):
    if start == goal:
        return 1
    allowed = set(words)
    steps = {start: 1}
    queue = [start]
    while len(queue) > 0:
        word = queue.pop(0)
        for i in range(len(word)):
            for letter in "abcdefghijklmnopqrstuvwxyz":
                new = word[:i] + letter + word[i + 1:]
                if new in allowed and new not in steps:
                    steps[new] = steps[word] + 1
                    if new == goal:
                        return steps[new]
                    queue.append(new)
    return 0
''',
       [("cold to warm takes 5 words", 'call("ladder", "cold", "warm", ["cord", "card", "ward", "warm", "word", "worm", "wore"]) == 5'),
        ("Finds the shortest ladder, not the first one", 'call("ladder", "aaa", "ccc", ["baa", "bba", "bbb", "bbc", "bcc", "ccc", "caa", "cca"]) == 4'),
        ("Every word on the way must be in the list", 'call("ladder", "cold", "warm", ["cord", "card", "warm"]) == 0'),
        ("No way through gives 0", 'call("ladder", "cat", "dog", ["cot", "cog"]) == 0'),
        ("A word is a ladder of 1 to itself", 'call("ladder", "same", "same", []) == 1')],
       hints=["Store how many words it took to reach each word, starting with `{start: 1}`, and search level by level with a queue.",
              "To find a word's neighbours, try every letter in every position and keep the results that are in the list."],
       wrong=['''def ladder(start, goal, words):
    def differ(a, b):
        return len(a) == len(b) and sum(1 for x, y in zip(a, b) if x != y) == 1

    def go(word, used):
        if word == goal:
            return len(used)
        for w in words:
            if w not in used and differ(w, word):
                found = go(w, used + [w])
                if found:
                    return found
        return 0

    return go(start, [start])
'''],
       explain="A depth first search returns the first ladder it finds, which can be long: 7 words from aaa to ccc instead of 4. Breadth first search reaches every word by the fewest steps, so the first time it meets goal is the shortest."),
]

TOPIC = PTopic(
    slug="graphs",
    title="Graphs",
    short="Adjacency lists and matrices, depth and breadth first search, shortest paths, Dijkstra.",
    icon="i-route",
    blurb="Store graphs as adjacency lists and matrices, traverse them depth first and breadth first, count their pieces, find shortest routes with breadth first search and Dijkstra's algorithm, and put tasks in order.",
    skills=["Adjacency lists and adjacency matrices", "Depth first and breadth first traversal",
            "Connected components", "Shortest routes by breadth first search",
            "Dijkstra's algorithm on weighted graphs", "Topological sorting"],
    revise=[("Trees and graphs", "/python/trees-and-graphs/"), ("Dijkstra's algorithm", "/python/dijkstra-and-a-star/")],
    minutes=120,
    reminder="""
### Storing a graph

```python
graph = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}     # adjacency list
print(graph["A"])                  # the neighbours of A

matrix = [[0, 1, 1],               # adjacency matrix for A, B, C
          [1, 0, 0],
          [1, 0, 0]]
print(matrix[0][1])                # 1: an edge joins A and B
```

### Depth first and breadth first

```python
graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}

def dfs(vertex, visited):
    visited.append(vertex)
    for n in graph[vertex]:
        if n not in visited:
            dfs(n, visited)        # go deep first
    return visited

def bfs(start):
    visited = [start]
    queue = [start]
    while len(queue) > 0:
        vertex = queue.pop(0)
        for n in graph[vertex]:
            if n not in visited:
                visited.append(n)
                queue.append(n)    # finish this level first
    return visited

print(dfs("A", []), bfs("A"))
```
""",
    exercises=EXERCISES,
)
