locations = {}
# Either (int,int), (str, int, int) or (str,str). For exact pos, relative pos, or in between 2 nodes

def halfway(node1,node2):

  dx: float = node2[0] - node1[0]
  dy: float = node2[1] - node1[1]

  dx /= 2
  dy /= 2

  if dx.is_integer() and dy.is_integer(): # Expect the distances to be even
    return (node1[0] + int(dx), node1[1] + int(dy))
  else:
    raise TypeError

# if location is relative or between 2, the update to exact when able
def locate(node: str) -> tuple[int,int]: 

  l = locations[node]

  if len(l) == 3: # relative pos
    x,y = l[1],l[2]
    relative_to = locate(l[0])

    location = (relative_to[0]+x,relative_to[1]+y)
    locations[node] = location
    return location

  if isinstance(l[0],int): # exact pos
    return l

  if isinstance(l[0],str): # between

    node1 = locate(l[0])
    node2 = locate(l[1])

    location = halfway(node1,node2)
    locations[node] = location
    return location

  raise RuntimeError("Not recognized data format")



with open("input.txt") as f:

  for line in f.readlines():
    line = line.strip()
    if "is at" in line:
      node, coords = line.split(" is at ")

      x,y = coords.split(',')
      locations[node] = (int(x),int(y))

    elif "from" in line:
      node, _, coords,_,node2 = line.split()

      x,y = coords.split(',')

      locations[node] = (node2,int(x),int(y))


    else:
      node, _, _, node1, _, node2 = line.split()

      locations[node] = (node1,node2)

print(locate("SHOVEL"))