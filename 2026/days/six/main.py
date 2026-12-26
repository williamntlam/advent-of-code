"""

First, let's define all the nodes in the form of a graph.
From there, as we loop through the input, we can form the edges.
Maybe then we can create a function that prints the graph.

So the entire graph is connected but I have to print it out somehow
I need structure. Maybe I can use some type of 2D array to map all the nodes 
in a proper way?

Do BFS from 4 corners, save shortest path from each corner to all nodes.
Find the node that has the same distnace to all corners.

"""

from collections import deque
distance_from_corners = {} # node: [d1, d2, d3, 4]


class Node:
    def __init__(self, name, edges=None):
        self.name = name
        self.edges = edges if edges is not None else []

def bfs(start_node):
    queue = deque([(start_node, 0)])
    visited = set()
    while queue:
        current, distance = queue.popleft()
        if current in visited:
            continue
        visited.add(current)

        if current not in distance_from_corners:
            distance_from_corners[current] = []
        else:
            distance_from_corners[current].append(distance)

        for neighbour in current.edges:
            queue.append((neighbour, distance + 1))

def part_one():

    graph = {}
    corners = []

    with open("../../inputs/six/input.txt", "r", encoding="utf-8") as file:
        for line in file:
            source_node, neighbour_nodes_str = line.split('-')
            neighbour_nodes = neighbour_nodes_str.strip().split(",")

            source_node = str(source_node)

            if source_node not in graph:
                graph[source_node] = Node(source_node, [])

            for neighbour_node in neighbour_nodes:
                if neighbour_node not in graph:
                    graph[neighbour_node] = Node(neighbour_node, [])


    with open("../../inputs/six/input.txt", "r", encoding="utf-8") as file:
        for line in file:
            source_node, neighbour_nodes_str = line.split('-')
            neighbour_nodes = neighbour_nodes_str.strip().split(",")

            source_node = str(source_node)
            for neighbour_node in neighbour_nodes:
                graph[source_node].edges.append(graph[neighbour_node])
                graph[neighbour_node].edges.append(graph[source_node])

    for node in graph:
        if len(graph[node].edges) == 2:
            corners.append(graph[node])

    print(corners)
    print(len(corners))

    for corner in corners:
        bfs(corner)

    print(distance_from_corners)
    for node in distance_from_corners:
        distances = distance_from_corners[node]
        if len(set(distances)) == 1:
            print(node.name)

part_one()