from functools import partial



def appends(a,current): return int(str(current) + str(a))

def multi(a,current): return current*a

def div(a,current): return current//a

def rep(a,b,current): return int(str(current).replace(str(a),str(b)))

def octal(current):
  new = ""
  while current != 0:
    new += str(current & 0b111)
    current = current >> 3
  
  new = new or '0'
  return int(new[::-1])

def bksp(current): return int(str(current)[:-1]) if current > 9 else 0

def nop(current): return current



buttons = [nop]

with open("input.txt") as f:
  words = f.readline().split()

  for word in words:

    word = word.strip("[]")

    first_char = word[0]

    if not first_char.isdigit():

      if first_char == "/":
        buttons.append(partial(div,int(word[1:])))
      elif first_char == "*":
        buttons.append(partial(multi,int(word[1:])))
      elif first_char == "b":
        buttons.append(bksp)
      elif first_char == "o":
        buttons.append(octal)

      continue 

    word = word.split("->")

    if len(word) == 1:
      buttons.append(partial(appends,int(word[0])))
    else:
      # only replace left
      buttons.append(partial(rep,int(word[0]),int(word[1])))


possible_vals = set()

for first in buttons:
  for second in buttons:
    for third in buttons:
      num = third(second(first(0)))
      possible_vals.add(num)

print(sum(possible_vals))