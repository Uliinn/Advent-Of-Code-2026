from collections import defaultdict

TREE = '#'
trees = set()

lines = []

with open("input.txt") as f:
  lines = f.readlines()

ROWS = len(lines)
COLS = len(lines[0].strip())

for row,line in enumerate(lines):
  line = line.strip()
  for col,ch in enumerate(line):
    if ch == TREE:
      trees.add((row,col))


squares = 0

for upleft_row,upleft_col in trees:
  # downleft corner
  for upright_row,upright_col in filter(lambda x: x[0] >= upleft_row and x[1] >= upleft_col, trees):
    dcol = upright_col - upleft_col
    drow = upright_row - upleft_row

    #skips both if the upright corner is upleft corner 
    #and if upright corner is directly under upleft (already accounted for)
    if dcol == 0: 
      continue

    rotated_side_length_row = dcol
    rotated_side_length_col = -drow
    downleft = (upleft_row+rotated_side_length_row,upleft_col+rotated_side_length_col)
    downright = (upright_row+rotated_side_length_row,upright_col+rotated_side_length_col)
    squares += 1 if downleft in trees and downright in trees else 0

print(squares)
