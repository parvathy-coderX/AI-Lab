from collections import deque

def bfs(graph, start, goal):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        # 🎯 Check if we reached the goal
        if vertex == goal:
            print("\nGoal found!")
            return

        for node in graph[vertex]:
            if node not in visited:
                visited.add(node)
                queue.append(node)
    
    print("\nGoal not found.")
