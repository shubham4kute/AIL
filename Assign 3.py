
# Map Coloring Problem using CSP

# 1. Define the map (states and their neighboring states)
graph = {
    'Maharashtra': ['Gujarat', 'Madhya Pradesh', 'Goa', 'Karnataka'],
    'Gujarat': ['Maharashtra', 'Rajasthan', 'Madhya Pradesh'],
    'Rajasthan': ['Gujarat', 'Madhya Pradesh'],
    'Madhya Pradesh': ['Gujarat', 'Rajasthan', 'Maharashtra'],
    'Goa': ['Maharashtra', 'Karnataka'],
    'Karnataka': ['Maharashtra', 'Goa']
}

# 2. Available colors
colors = ['Red', 'Green', 'Blue']

# 3. Store assigned colors
result = {}

# 4. Check whether a color is safe for a state
def is_safe(state, color):
    for neighbor in graph[state]:
        if neighbor in result and result[neighbor] == color:
            return False
    return True

# 5. Solve using Backtracking
def solve(state):
    if state == len(graph):
        return True

    current = list(graph.keys())[state]

    for color in colors:
        if is_safe(current, color):
            result[current] = color

            if solve(state + 1):
                return True

            del result[current]  # Backtrack

    return False

# 6. Display the result
if solve(0):
    print("Map Coloring Solution:")
    for state, color in result.items():
        print(state, ":", color)
else:
    print("No solution exists")
