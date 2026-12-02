from collections import Counter


with open("input.txt") as f:
  program = f.readline()

colors = list("roygbv")

total_steps = 0
current_c = 'r'

counter = Counter(program)
for color in colors:
  total_steps += len(colors)*counter.get(color,0)
  total_steps -= 1 #For the next colors step one iteration is len(steps) -1

total_steps+= 1 #Compensate for last color

print(total_steps)
  
