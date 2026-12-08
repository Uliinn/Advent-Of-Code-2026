
with open("input.txt") as f:
  seed = f.readline().strip().split()[-1]
  start = int(f.readline().strip().split()[-1])
  length = int(f.readline().strip().split()[-1])


word = seed

i = 0

while len(word) < start + length:

  l = i + 1

  word += word[i:i+l][::-1]
  i += 1
print(word[start-1:start-1+length])
