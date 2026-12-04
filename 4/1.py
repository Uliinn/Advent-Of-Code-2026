f = open("input.txt")
lines = f.readlines()
f.close()


total = 0
for barcode in lines:
  barcode = list(barcode.strip())

  length = 0
  passed = False
  while length+1 < len(barcode) and not passed:
    length += 1

    passed = True
    for i in range(length):
      colors = set(barcode[i::length]) #start at i and step "length"'
      if not (len(colors) == 1 or (len(colors) == 2 and '?' in colors)):
        passed = False
        break
    
  if not passed: length += 1
  print(length)
  total += length




print(total)

