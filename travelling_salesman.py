import math

def tsp_dfs(graph, visited, curr_pos, n, count, cost, start, best):
    # Base case: all cities visited
    if count == n and graph[curr_pos][start] > 0:
        total_cost = cost + graph[curr_pos][start]
        if total_cost < best['cost']:
            best['cost'] = total_cost
            best['path'] = visited[:] + [start]
        return

    # Explore unvisited cities
    for city in range(n):
        if visited[city] == 0 and graph[curr_pos][city] > 0:
            visited[city] = 1
            tsp_dfs(graph, visited, city, n, count + 1, cost + graph[curr_pos][city], start, best)
            visited[city] = 0  # Backtrack


def main():
    n = int(input("Enter number of cities: "))
    graph = []

    print("\nEnter the cost matrix:")
    for i in range(n):
        row = list(map(int, input().split()))
        graph.append(row)

    start = 0  # Starting city
    visited = [0] * n
    visited[start] = 1

    best = {'cost': math.inf, 'path': []}

    tsp_dfs(graph, visited, start, n, 1, 0, start, best)

    print("\n--- TSP RESULT ---")
    print("Optimal Path:", " -> ".join(f"City{c}" for c in best['path']))
    print("Minimum Cost:", best['cost'])


if __name__ == "__main__":
    main()

