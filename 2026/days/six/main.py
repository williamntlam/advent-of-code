"""

First, let's define all the nodes in the form of a graph.
From there, as we loop through the input, we can form the edges.
Maybe then we can create a function that prints the graph.
Maybe I can map the nodes onto a 2D array.

"""

class Node:
    def __init__(self, name, edges=None):
        self.name = name
        self.edges = edges if edges is not None else []

def part_one():

    graph = {}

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
            print(graph[source_node].edges)

part_one()