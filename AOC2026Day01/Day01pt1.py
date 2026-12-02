#Get the input file
input = open("input.txt")

#Dictionary stores IDs {"ID#": count}
ids: dict[str, int] = {}

#Read line by line
for line in input:
    line = line.strip()

    #Add to dictionary if it doesn't exist, else add to the count
    if not line in ids.keys():
        ids[line] = 1
    else:
        ids[line] += 1

#Sort the ids by count
sortedIDs = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))

#Multiply the top three counts
i: int = 0
total: int = 1
for num in sortedIDs.keys():
    if i >= 3:
        break

    total *= int(num)
    i += 1

print(f"The total is: {total}")
