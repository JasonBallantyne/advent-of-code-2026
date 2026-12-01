# Part 1
# find the 3 most common IDs in the input and multiply them


# read the input
with open("input.txt") as f:
    data = f.read()
    clean = data.split()
    
# create empty dict
counts = {}

# check if id exists in dict, if not add it to dict with a value of 1, if exists +=1 value
for num in clean:
    if num in counts:
        counts[num] +=1
    else:
        counts[num] = 1

# sort desc
sorted_desc = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)

# take top 3 ids
top_3 = sorted_desc[0:3]
top_ids = []

for pair in top_3:
    top_ids.append(int(pair[0]))

# multiply and print
result_top = 1
for x in top_ids:
    result_top *= x
print(f"Part 1: {result_top}")


# Part 2
# find the 3 least common IDs and multiply them

# sort asc
sorted_asc = sorted(counts.items(), key=lambda pair: pair[1])

# take the bottom 3 ids
bottom_3 = sorted_asc[0:3]
bottom_ids = []

for pair in bottom_3:
    bottom_ids.append(int(pair[0]))

# multiply and print
result_bottom = 1
for x in bottom_ids:
    result_bottom *= x
print(f"Part 2: {result_bottom}")