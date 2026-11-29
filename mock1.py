
import heapq
import math

graph = {
    "Mumbai": {"Pune": 120, "Surat": 230},
    "Pune": {"Mumbai": 120, "Nashik": 130},
    "Nashik": {"Pune": 130, "Surat": 160, "Aurangabad": 140},
    "Surat": {"Mumbai": 230, "Nashik": 160, "Vadodara": 130},
    "Aurangabad": {"Nashik": 140, "Nagpur": 230},
    "Vadodara": {"Surat": 130, "Ahmedabad": 110},
    "Ahmedabad": {"Vadodara": 110, "Udaipur": 170},
    "Udaipur": {"Ahmedabad": 170, "Jaipur": 160},
    "Nagpur": {"Aurangabad": 230, "Hyderabad": 220},
    "Hyderabad": {"Nagpur": 220, "Jaipur": 650},
    "Jaipur": {"Udaipur": 160, "Hyderabad": 650}
}

positions = {
    "Pune": (2, 0),
    "Mumbai": (0, 0),
    "Nashik": (2, 2),
    "Surat": (0, 4),
    "Aurangabad": (4, 2),
    "Vadodara": (1, 6),
    "Ahmedabad": (1, 8),
    "Udaipur": (3, 10),
    "Nagpur": (7, 4),
    "Hyderabad": (7, 0),
    "Jaipur": (5, 12)
}


def heuristic(city, goal):
    return math.dist(positions[city], positions[goal]) * 50


def ucs(start, goal):
    pq = [(0, start, [start])]
    dist = {start: 0}
    nodes = 0

    while pq:
        cost, city, path = heapq.heappop(pq)

        if cost > dist[city]:
            continue

        nodes += 1

        if city == goal:
            return path, cost, nodes

        for neighbour, weight in graph[city].items():
            new_cost = cost + weight

            if new_cost < dist.get(neighbour, float("inf")):
                dist[neighbour] = new_cost
                heapq.heappush(
                    pq, (new_cost, neighbour, path + [neighbour])
                )

    return None, float("inf"), nodes


def astar(start, goal):
    pq = [(heuristic(start, goal), 0, start, [start])]
    dist = {start: 0}
    nodes = 0

    while pq:
        f, cost, city, path = heapq.heappop(pq)

        if cost > dist[city]:
            continue

        nodes += 1

        if city == goal:
            return path, cost, nodes

        for neighbour, weight in graph[city].items():
            new_cost = cost + weight

            if new_cost < dist.get(neighbour, float("inf")):
                dist[neighbour] = new_cost
                new_f = new_cost + heuristic(neighbour, goal)

                heapq.heappush(
                    pq,
                    (new_f, new_cost, neighbour, path + [neighbour])
                )

    return None, float("inf"), nodes


start = input("Source city: ").strip().title()
goal = input("Destination city: ").strip().title()

if start not in graph or goal not in graph:
    print("Invalid city name!")
else:
    for name, fn in [("UCS", ucs), ("A*", astar)]:
        path, cost, nodes = fn(start, goal)

        print("\n", name)
        print("Path:", path)
        print("Distance:", cost, "km")
        print("Expanded nodes:", nodes)
