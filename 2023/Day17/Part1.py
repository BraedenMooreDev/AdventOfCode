import sys
from aoclib import *
import math
import re
from copy import deepcopy
DAY = 17
PART = 1

a = get_example(DAY, 0)
# a = get_input(DAY)
# a = """1111
# 2221
# 2221
# 2221""".split("\n")
ans = 0
grid = []

for row in a:
	grid.append(list(row))

init_graph = {}
for i in range(len(a) * len(a[0])):
	init_graph[i] = {}

for y in range(len(a)):
	for x in range(len(a[0])):
		if x < len(a[0]) - 1: init_graph[y * len(a[0]) + x][y * len(a[0]) + (x + 1)] = (int(a[y][x + 1]), ">")
		if x > 0: init_graph[y * len(a[0]) + x][y * len(a[0]) + (x - 1)] = (int(a[y][x - 1]), "<")
		
		if y < len(a) - 1: init_graph[y * len(a[0]) + x][(y + 1) * len(a[0]) + x] = (int(a[y + 1][x]), "V")
		if y > 0: init_graph[y * len(a[0]) + x][(y - 1) * len(a[0]) + x] = (int(a[y - 1][x]), "^")
		
class Graph(object):
	def __init__(self, nodes, init_graph):
		self.nodes = nodes
		self.graph = self.construct_graph(nodes, init_graph)
		
	def construct_graph(self, nodes, init_graph):
		'''
		This method makes sure that the graph is symmetrical. In other words, if there's a path from node A to B with a value V, there needs to be a path from node B to node A with a value V.
		'''
		graph = {}
		for node in nodes:
			graph[node] = {}
		
		graph.update(init_graph)
		
		for node, edges in graph.items():
			for adjacent_node, value in edges.items():
				if graph[adjacent_node].get(node, False) == False:
					graph[adjacent_node][node] = value
					
		return graph
	
	def get_nodes(self):
		"Returns the nodes of the graph."
		return self.nodes
	
	def get_outgoing_edges(self, node):
		"Returns the neighbors of a node."
		connections = []
		for out_node in self.nodes:
			if self.graph[node].get(out_node, False) != False:
				connections.append(out_node)
		return connections
	
	def value(self, node1, node2):
		"Returns the value of an edge between two nodes."
		return self.graph[node1][node2]

graph = Graph(range(len(a) * len(a[0])), init_graph)
					   
def dijkstra_algorithm(graph, start_node):
	unvisited_nodes = list(graph.get_nodes())
	shortest_path = {}
	previous_nodes = {}
	inRowCount = 0
	# We'll use max_value to initialize the "infinity" value of the unvisited nodes   
	max_value = sys.maxsize
	for node in unvisited_nodes:
		shortest_path[node] = {"^":(max_value, ""), ">":(max_value, ""), "v":(max_value, ""), "<":(max_value, "")}
	# However, we initialize the starting node's value with 0   
	shortest_path[start_node] = {"^":(max_value, ""), ">":(0, ""), "v":(0, ""), "<":(max_value, "")}
	 
	while unvisited_nodes:
		current_min_node = None
		for node in unvisited_nodes: # Iterate over the nodes
			for dirA in ["^", ">", "v", "<"]:
				for dirB in ["^", ">", "v", "<"]:
					if current_min_node == None or shortest_path[node][dirA][0] < shortest_path[current_min_node][dirB][0]:
						current_min_node = node

		# The code block below retrieves the current node's neighbors and updates their distances
		neighbors = graph.get_outgoing_edges(current_min_node)
		for neighbor in neighbors:
			for dirA in ["^", ">", "v", "<"]:
				val, dir = list(graph.value(current_min_node, neighbor))
				tentative_val = shortest_path[current_min_node][dirA][0] + val
				tentative_dir = shortest_path[current_min_node][dirA][1][-3:] + dir

				for dirB in ["^", ">", "v", "<"]:
					if tentative_val < shortest_path[neighbor][dirB][0] and not re.search(r'(.)\1\1\1|(<>)|(><)|(\^v)|(v\^)', tentative_dir):
						shortest_path[neighbor][dirA] = (tentative_val, tentative_dir)
						# We also update the best path to the current node
						previous_nodes[neighbor] = current_min_node
					
		unvisited_nodes.remove(current_min_node)
		# print(current_min_node)
		# print(unvisited_nodes)
		# print(previous_nodes)
		# print()
		# print(shortest_path)
		# print("-------")
	return previous_nodes, shortest_path

def print_result(previous_nodes, shortest_path, start_node, target_node):
	path = []
	node = target_node
	
	while node != start_node:
		path.append(str(node))
		print(node)
		# grid[math.floor(node / len(a[0]))][node % len(a[0])] = shortest_path[node][1][-1]
		node = previous_nodes[node]
 
	# Add the start node manually
	path.append(str(start_node))
	
	print("We found the following best path with a value of {}.".format(shortest_path[target_node][0]))
	print(" -> ".join(reversed(path)))
	return shortest_path[target_node][0]

previous_nodes, shortest_path = dijkstra_algorithm(graph=graph, start_node=0)
print_result(previous_nodes, shortest_path, start_node=0, target_node=len(a) * len(a[0]) - 1)

print()
for row in a:
	print(" ".join(list(row)))
	   
print()
for row in grid:
	print(" ".join(row))
print()

print(ans)
# submit(DAY, PART, int(ans))