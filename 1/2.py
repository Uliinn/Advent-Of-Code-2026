counter = {}
seen = set()
with open("input.txt") as f:
  for line in f.readlines():
    id = int(line)

    if id in seen:
      counter[id] += 1
    else:
      seen.add(id)
      counter[id] = 1

sorted_ids_after_count = sorted(seen,key=lambda x: counter[x],reverse=True)


print(sorted_ids_after_count[-1]*sorted_ids_after_count[-2]*sorted_ids_after_count[-3])
