from queue import PriorityQueue

def get_graph():
    graph = {}
    n = int(input("Enter number of edges: "))
    print("Enter edges as: node1 node2 cost")
    for _ in range(n):
        u, v, cost = input().split()
        cost = int(cost)
        graph.setdefault(u, []).append((v, cost))
        graph.setdefault(v, []).append((u, cost))  # if undirected
    return graph

def get_heuristics():
    h = {}
    n = int(input("Enter number of heuristic values: "))
    print("Enter heuristic as: node h_value")
    for _ in range(n):
        node, val = input().split()
        h[node] = int(val)
    return h

# ------------------ GREEDY BEST FIRST SEARCH ------------------
def greedy_bfs(graph, start, goal, h):
    visited = set()
    pq = PriorityQueue()
    pq.put((h[start], start, [start]))  # (priority=h(n), node, path)

    while not pq.empty():
        _, current, path = pq.get()
        print(f"Visiting: {current} (path: {path})")

        if current == goal:
            print("Goal found! ✅ Path:", " -> ".join(path))
            return

        if current not in visited:
            visited.add(current)
            for neighbor, cost in graph.get(current, []):
                if neighbor not in visited:
                    pq.put((h[neighbor], neighbor, path + [neighbor]))

    print("Goal not found ❌")


# ------------------ A* SEARCH ------------------
def a_star(graph, start, goal, h):
    pq = PriorityQueue()
    pq.put((h[start], start, 0, [start]))  # (f, node, g, path)
    visited = {}

    while not pq.empty():
        f, current, g, path = pq.get()
        print(f"Visiting: {current}, g={g}, h={h[current]}, f={f}, path={path}")

        if current == goal:
            print("Goal found! ✅ Path:", " -> ".join(path), "Total cost =", g)
            return

        if current not in visited or g < visited[current]:
            visited[current] = g
            for neighbor, cost in graph.get(current, []):
                new_g = g + cost
                f_new = new_g + h[neighbor]
                pq.put((f_new, neighbor, new_g, path + [neighbor]))

    print("Goal not found ❌")


# ------------------ MAIN ------------------
if __name__ == "__main__":
    graph = get_graph()
    h = get_heuristics()
    start = input("Enter start node: ")
    goal = input("Enter goal node: ")

    print("\n--- GREEDY BEST FIRST SEARCH ---")
    greedy_bfs(graph, start, goal, h)

    print("\n--- A* SEARCH ---")
    a_star(graph, start, goal, h)
