from collections import deque

# BFS, with start set of all 4 corners. Then the final visited will be the middle.

corners = []
graph = {}

def edge(n1,n2):
  global graph

  if n1 not in graph.keys():
    graph[n1] = []
  if n2 not in graph.keys():
      graph[n2] = []

  graph[n1].append(n2)
  graph[n2].append(n1)
    


with open("input.txt") as f:

  for line in f.readlines():
    node, rest = line.strip().split("-")

    for neighbour in rest.split(","):
      edge(node,neighbour)

N = len(graph.keys())
for key in graph.keys():
  if len(graph[key]) == 2:
    corners.append(key)


visited = set()
bfs = deque(corners)

last = None
while bfs and len(visited) < N:
  node = bfs.popleft()

  if node in visited: continue
  visited.add(node)

  for neighbour in graph[node]:
    bfs.append(neighbour)

  last = node

print(last)