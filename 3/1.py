from collections import defaultdict

TREE = '#'
trees = set()

lines = []

with open("input.txt") as f:
  lines = f.readlines()

ROWS = len(lines)
COLS = len(lines[0].strip())
trees_on_row = [set() for _ in range(ROWS)]
trees_on_col = [set() for _ in range(COLS)]


for row,line in enumerate(lines):
  line = line.strip()
  for col,ch in enumerate(line):
    if ch == TREE:
      trees.add((row,col))

      trees_on_col[col].add(row)
      trees_on_row[row].add(col)

squares = 0

for row,col in trees:
  # downleft corner
  for downleft_row in filter(lambda x: x > row, trees_on_col[col]):
    side_length = downleft_row - row

    squares += 1 if (row,col+side_length) in trees and (downleft_row,col+side_length) in trees else 0

print(squares)



