
from queue import PriorityQueue

# Heuristic functions
def misplaced_tiles(state, goal):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])

def manhattan_distance(state, goal):
    # Precompute goal positions for speed
    goal_pos = {val: idx for idx, val in enumerate(goal)}
    dist = 0
    for idx, val in enumerate(state):
        if val == 0: 
            continue
        goal_idx = goal_pos[val]
        r1, c1 = divmod(idx, 3)
        r2, c2 = divmod(goal_idx, 3)
        dist += abs(r1 - r2) + abs(c1 - c2)
    return dist

# Print state nicely
def print_state(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# Generate neighbors by computing valid moves dynamically
def get_neighbors(state):
    neighbors = []
    idx = state.index(0)               # position of blank
    r, c = divmod(idx, 3)
    deltas = [(-1,0),(1,0),(0,-1),(0,1)]  # up, down, left, right
    for dr, dc in deltas:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            new_state = state[:]                      # copy
            new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
            neighbors.append(new_state)
    return neighbors

# Best-First Search (Greedy) using chosen heuristic
def best_first_search(start, goal, heuristic_fn):
    visited = set()
    pq = PriorityQueue()
    pq.put((heuristic_fn(start, goal), start, [start]))

    while not pq.empty():
        h, current, path = pq.get()

        # If already visited (we use states as tuples for set membership)
        cur_t = tuple(current)
        if cur_t in visited:
            continue

        print("Exploring state with h(n) =", h)
        print_state(current)

        if current == goal:
            print("✅ Goal Reached!")
            print("Total Moves (Cost):", len(path) - 1)
            return path

        visited.add(cur_t)

        for neighbor in get_neighbors(current):
            neigh_t = tuple(neighbor)
            if neigh_t not in visited:
                pq.put((heuristic_fn(neighbor, goal), neighbor, path + [neighbor]))

    print("❌ No solution found.")
    return None

# ----------- MAIN -----------
if __name__ == "__main__":
    print("Enter the initial state (9 numbers, use 0 for blank), e.g.:")
    print("1 2 3 4 0 6 7 5 8")
    start = [int(x) for x in input().split()]
    goal = [1,2,3,4,5,6,7,8,0]

    print("\nChoose heuristic: 1 = Misplaced tiles (fast), 2 = Manhattan distance (better)")
    choice = input().strip()
    if choice == '2':
        h_fn = manhattan_distance
    else:
        h_fn = misplaced_tiles

    print("\n--- Best First Search (Greedy) for 8-Puzzle ---\n")
    path = best_first_search(start, goal, h_fn)

    if path:
        print("\n--- Path to Goal ---")
        for i, p in enumerate(path):
            print("Move:", i)
            print_state(p)




