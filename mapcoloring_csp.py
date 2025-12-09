def is_valid(region, color, assignment, neighbors):
    """
    Check if the current color assignment is valid.
    """
    for neighbor in neighbors.get(region, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtrack(assignment, regions, colors, neighbors):
    """
    Backtracking function to assign colors to each region.
    """
    # If all regions are colored, return assignment
    if len(assignment) == len(regions):
        return assignment

    # Select the next uncolored region
    for region in regions:
        if region not in assignment:
            break

    # Try all possible colors for this region
    for color in colors:
        if is_valid(region, color, assignment, neighbors):
            assignment[region] = color
            result = backtrack(assignment, regions, colors, neighbors)
            if result:
                return result
            # Backtrack
            del assignment[region]

    return None


# ---------- MAIN PROGRAM ----------
if __name__ == "__main__":
    # Input regions
    n = int(input("Enter number of regions: "))
    regions = []
    for i in range(n):
        r = input(f"Enter name of region {i+1}: ")
        regions.append(r)

    # Input colors
    m = int(input("\nEnter number of colors available: "))
    colors = []
    for i in range(m):
        c = input(f"Enter color {i+1}: ")
        colors.append(c)

    # Input neighbors
    neighbors = {}
    print("\nEnter adjacency list (neighbors separated by spaces):")
    for region in regions:
        adj = input(f"Neighbors of {region}: ").split()
        neighbors[region] = adj

    print("\nRegions:", regions)
    print("Colors:", colors)
    print("Neighbors:", neighbors)

    # Solve CSP
    print("\n--- Solving Map Coloring CSP ---")
    assignment = {}
    result = backtrack(assignment, regions, colors, neighbors)

    if result:
        print("\n✅ Coloring found:")
        for region, color in result.items():
            print(f"{region} → {color}")
    else:
        print("\n❌ No valid coloring possible with given colors.")

