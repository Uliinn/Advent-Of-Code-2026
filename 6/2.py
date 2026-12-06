# Real ugly but essentially dijkstra to get what corners are adjacent.
# Then, from comparing the distance, for each node in a "flooded diagonal" from a corner 0, to an adjacent corner, then set fill the grid up
# But now it can be rotated and mirrored, and the real coordinates also has a translation.
# By using some linear algebra, knowing what function turns our custom coordinates for id 1,2,3 to their real coordinates, we can get a function
# that we directly apply on our custom coordinates for light with id 2026, and then we get it.
# Could absolutely shorten it down and make it easier to follow, but it is too late now.

import heapq

coords={
  "1":(47,30),
  "2":(29,59),
  "3":(56,35)
}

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

side_length = int(N**0.5)


def dijkstras(start) -> dict[str,int]: # key: node -> value: steps
  heap = [(0,start)]

  m = {}

  while heap and len(m) < N:
    steps, node = heapq.heappop(heap)
    if node in m: continue

    m[node] = steps

    for neighbour in graph[node]:
      heapq.heappush(heap,(steps+1,neighbour))

  return m


# . . . . . . cf
#
# .
# \ .
# \\ .
#c0\\ . . . . ca


ms = [dijkstras(corner) for corner in corners] # Last corner not necessary

ca = 1 if ms[0][corners[1]] < ms[0][corners[2]] else 2 # One of these will be an adjacent corner

cf = max(range(4),key=lambda x: ms[0][corners[x]])

ca_dijkstra = ms[ca]

nodes_of_interest = {'1': None,
                     '2': None,
                     '3': None,
                     '2026': None}

grid = [[None for i in range(side_length)] for _ in range(side_length)]

# grid[0][0] = corners[0]
# grid[-1][0] = corners[ca]

heap = [(0,corners[0])]
steps_from_0 = 0
current_diag = []

visited = set()

while steps_from_0 < side_length:
  steps, node = heapq.heappop(heap)

  if node in visited: continue
  visited.add(node)
  
  if steps != steps_from_0:
    # flush diag etc
    current_diag.sort(key= lambda n: ca_dijkstra[n], reverse=True) #from farthest from ca to closest
    row,col = 0, steps_from_0
    while col > -1 and row < side_length: # col is also == iteration
      n = current_diag[row]
      grid[row][col] = n # row is also == idx
      for noi in nodes_of_interest.keys():
        if noi == n:
          nodes_of_interest[n] = (row,col)
      col -= 1
      row += 1

    current_diag = []
    steps_from_0 = steps
    
  current_diag.append(node)
  
  for neighbour in graph[node]:
    if neighbour not in visited:
      heapq.heappush(heap,(steps+1,neighbour))


# . . . . . . cf
#
# .
# \ .
# \\ .
#c0\\ . . . . ca

heap = [(0,corners[cf])]
steps_from_cf = 0
current_diag = []

visited_cf = set()

while heap: # Last condition to make it empty
  steps, node = heapq.heappop(heap)

  if node in corners and node != corners[cf] and steps == steps_from_cf:
    break # Finsihed

  if node in visited_cf: continue
  visited_cf.add(node)
  
  if steps != steps_from_cf:
    # flush diag etc
    current_diag.sort(key= lambda n: ca_dijkstra[n]) #from farthest from ca to closest
    row,col = side_length-1, side_length-1 - steps_from_cf
    i = 0
    while (side_length > col and col > -1) and (side_length > row and row > -1): # col is also == iteration
      n = current_diag[i]
      grid[row][col] = n # row is also == idx
      for noi in nodes_of_interest.keys():
              if noi == n:
                nodes_of_interest[n] = (row,col)
      i += 1
      col += 1
      row -= 1

    current_diag = []
    steps_from_cf = steps
    
  current_diag.append(node)

  for neighbour in graph[node]:
    if neighbour not in visited_cf:
      heapq.heappush(heap,(steps+1,neighbour))


x1,y1 = nodes_of_interest['1']
x2,y2 = nodes_of_interest['2']
x3,y3 = nodes_of_interest['3']

X1,Y1 = coords['1']
X2,Y2 = coords['2']
X3,Y3 = coords['3']


a, b = x2 - x1, x3 - x1 
c, d = y2 - y1, y3 - y1
e, f = X2 - X1, X3 - X1 
g, h = Y2 - Y1, Y3 - Y1

det = a*d -c*b 

m11 = (e*d-f*c) / det 
m12 = (-e*b+f*a) / det 
m21 = (g*d-h*c) / det 
m22 = (-g*b+h*a) / det 

t1 = X1 - (m11*x1 +m12*y1)
t2 = Y1 - (m21*x1 +m22*y1)


x,y = nodes_of_interest['2026']

X,Y = m11*x+m12*y + t1, m21*x+m22*y + t2

print(int(X),int(Y))