def vacuum_cleaner():
    # Step 1: Input initial room states
    goal_states = {'A': 'CLEAN', 'B': 'CLEAN'}
    cost = 0

    print("Enter initial state of Room A (CLEAN / DIRTY): ", end="")
    state_A = input().strip().upper()
    print("Enter initial state of Room B (CLEAN / DIRTY): ", end="")
    state_B = input().strip().upper()

    print("Enter vacuum location (A / B): ", end="")
    vacuum_location = input().strip().upper()

    print("\n--- Cleaning Process ---")

    # Step 2: Cleaning logic
    if vacuum_location == 'A':
        # Clean A if dirty
        if state_A == 'DIRTY':
            print("Room A is dirty. Cleaning A...")
            state_A = 'CLEAN'
            cost += 1  # Cleaning cost
        else:
            print("Room A is already clean.")

        # Move to B
        print("Moving to Room B...")
        cost += 1  # Movement cost

        # Clean B if dirty
        if state_B == 'DIRTY':
            print("Room B is dirty. Cleaning B...")
            state_B = 'CLEAN'
            cost += 1
        else:
            print("Room B is already clean.")

    elif vacuum_location == 'B':
        # Clean B if dirty
        if state_B == 'DIRTY':
            print("Room B is dirty. Cleaning B...")
            state_B = 'CLEAN'
            cost += 1
        else:
            print("Room B is already clean.")

        # Move to A
        print("Moving to Room A...")
        cost += 1  # Movement cost

        # Clean A if dirty
        if state_A == 'DIRTY':
            print("Room A is dirty. Cleaning A...")
            state_A = 'CLEAN'
            cost += 1
        else:
            print("Room A is already clean.")

    # Step 3: Print final state and total cost
    print("\n--- Final Room States ---")
    print("Room A:", state_A)
    print("Room B:", state_B)
    print("Performance measure (Total cost):", cost)

# Run the program
vacuum_cleaner()

