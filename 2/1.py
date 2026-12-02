


with open("input.txt") as f:
  program = f.readline()


colors = list("roygbv")

steps_to = {}

for i in range(len(colors)):
  for j in range(len(colors)):

    steps = j - i

    if steps < 1:
      steps += len(colors)

    steps_to[(colors[i],colors[j])] = steps

print(steps_to)

total_steps = 0
current_c = 'r'

for next_c in program:
  total_steps += steps_to[(current_c,next_c)]
  current_c = next_c

print(total_steps)

  
