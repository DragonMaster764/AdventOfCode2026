#Holds the barcodes
barcodes: list[str] = []

# Open the input file
with open("input.txt") as f:
    
    # Add each barcode to barcodes
    for line in f.readlines():        
        barcodes.append(line.strip())

#Keep track of the cost
total_cost: int = 0

#Go through each barcode
for barcode in barcodes:
    split_barcode: list[chr] = list(barcode)

    #Count the number of unique elements (minus question marks)
    num_uniq: int = len(set(split_barcode)) if '?' not in split_barcode else len(set(split_barcode)) - 1

    print(split_barcode)
    print(f"# Unique: {num_uniq}")

    #If num_uniq is 0 (so all '?' then we only need one instruction (just pick any color))
    if num_uniq == 0:
        total_cost += 1
        print("==============================")
        continue

    #Else, start from the num_uniq (the minimum instructions needed) and go to the length of the barcode
    #checking for an appropriate barcode length
    for i in range(num_uniq, len(split_barcode) + 1):

        #If it's the same length as the barcode length, add that score
        if i == len(split_barcode):
            print(f"Calculated instructions set size: {i}")
            total_cost += i #add the cost of the instruction set
            break

        instructions: list[chr] = split_barcode[0:i]
        
        #Go through each barcode element and check if that index mod the instruction set size leads 
        #to the same character or a ?
        valid_instruction: bool = True
        for y in range(i, len(split_barcode)):
            
            #i is the current instruction size
            if (split_barcode[y] != instructions[y % i]
                and split_barcode[y] != '?'
                and instructions[y % i] != '?'):
                valid_instruction = False
                break

            #If it was a ? that was matched (in the instruction set, then we will replace the ? with the unmatched color)
            if instructions[y % i] == '?':
                instructions[y % i] = split_barcode[y]

        if valid_instruction:
            print(f"Calculated instructions set size: {i}")
            total_cost += i #add the cost of the instruction set
            break

    print("==============================")

print("+-----------------------------+")
print(f"Total Cost: {total_cost}")
print("+-----------------------------+")