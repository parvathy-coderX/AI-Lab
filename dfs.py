def dfs(graph, start, goal, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(start)
    print(start, end=" ")

    # 🎯 Check if goal reached
    if start == goal:
        print("\nGoal found!")
        return True

    for node in graph[start]:
        if node not in visited:
            if dfs(graph, node, goal, visited):  # If goal found deeper
                return True
    
    return False  # Backtrack if not found

