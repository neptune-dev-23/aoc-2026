"""
Official Submitted Version
"""

with open("input.txt", "r", encoding="utf-8") as f:
    inputs = f.readlines()

occurrences = {}

for line in inputs: 
    try: 
        current_line = int(line.strip())
    except ValueError:
        print("Typerrror!")
        continue
    if current_line in occurrences.keys():
        occurrences[current_line]+= 1
    else:
        occurrences[current_line] = 1

top_3: list[int]= [0, 0, 0]
keys = list(occurrences.keys())
vals = list(occurrences.values())
for i in range(3):

    top_3[i] = keys[vals.index(max(vals))]
    print(vals.index(max(vals)))
    keys.remove(top_3[i])
    vals.remove(max(vals))

print(top_3)
print(top_3[0] * top_3[1] * top_3[2])
