from itertools import combinations

# Calculate total delivery time and priority
def calculate_totals(selected):
    time = sum(route[1] for route in selected)
    priority = sum(route[2] for route in selected)
    return time, priority


# 1. Brute Force Algorithm
def brute_force(capacity, routes):
    best = []
    best_priority = -1

    for r in range(len(routes) + 1):
        for selected in combinations(routes, r):
            time, priority = calculate_totals(selected)
            if time <= capacity and priority > best_priority:
                best_priority = priority
                best = list(selected)

    return best


# 2. Greedy Algorithm
def greedy(capacity, routes):
    sorted_routes = sorted(routes, key=lambda x: x[2] / x[1], reverse=True)
    selected = []
    remaining = capacity

    for route in sorted_routes:
        if route[1] <= remaining:
            selected.append(route)
            remaining -= route[1]

    return selected


# 3. Dynamic Programming Algorithm
def dynamic_programming(capacity, routes):
    W = round(capacity * 2)
    weights = [round(route[1] * 2) for route in routes]
    n = len(routes)

    dp = [[0 for j in range(W + 1)] for i in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            dp[i][w] = dp[i - 1][w]
            if weights[i - 1] <= w:
                include = routes[i - 1][2] + dp[i - 1][w - weights[i - 1]]
                dp[i][w] = max(dp[i][w], include)

    selected = []
    w = W

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(routes[i - 1])
            w -= weights[i - 1]

    selected.reverse()
    return selected


# 4. Backtracking Algorithm
def backtracking(capacity, routes):
    best = []
    best_priority = -1

    def explore(index, remaining, current, priority):
        nonlocal best, best_priority

        if index == len(routes):
            if priority > best_priority:
                best_priority = priority
                best = current.copy()
            return

        route = routes[index]

        # Include delivery route
        if route[1] <= remaining:
            current.append(route)
            explore(index + 1, remaining - route[1], current, priority + route[2])
            current.pop()

        # Exclude delivery route
        explore(index + 1, remaining, current, priority)

    explore(0, capacity, [], 0)
    return best


# Display Results
def display_result(name, selected, capacity):
    time, priority = calculate_totals(selected)

    print("\n================================")
    print(name)
    print("================================")
    print("Selected Delivery Routes:")

    if selected:
        for route in selected:
            print(route[0], "-", route[1], "hours - Priority:", route[2])
    else:
        print("No deliveries selected")

    print("Total Priority:", priority)
    print("Total Delivery Time:", time, "hours")
    print("Remaining Time:", round(capacity - time, 2), "hours")


# Main Program
print("DELIVERY ROUTE PLANNER")

capacity = float(input("\nEnter total available delivery hours: "))
n = int(input("Enter number of delivery locations: "))
routes = []

print("\nEnter Delivery Details:")

for i in range(n):
    print("\nDelivery", i + 1)
    name = input("Enter delivery location: ")
    hours = float(input("Enter travel and delivery time (hours): "))
    priority = int(input("Enter delivery priority points: "))

    if hours <= 0 or priority < 0:
        print("Invalid delivery details!")
        exit()

    routes.append((name, hours, priority))

if capacity <= 0 or n <= 0 or n > 12:
    print("Invalid input!")
    exit()

result1 = brute_force(capacity, routes)
result2 = greedy(capacity, routes)
result3 = dynamic_programming(capacity, routes)
result4 = backtracking(capacity, routes)

display_result("1. BRUTE FORCE", result1, capacity)
display_result("2. GREEDY ALGORITHM", result2, capacity)
display_result("3. DYNAMIC PROGRAMMING", result3, capacity)
display_result("4. BACKTRACKING", result4, capacity)
