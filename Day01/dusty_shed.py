

file1 = open('Day01/input1.txt', 'r')
Lines = file1.readlines()
file1.close

brojalica = {}

for line in Lines:
    broj = line.strip()
    # print(broj)
    if broj in brojalica:
        brojalica[broj] += 1
    else:
        brojalica[broj] = 1

sortirano = sorted(brojalica, key = lambda t: brojalica[t], reverse = True)

for broj in sortirano:
    print(f"{broj}: {brojalica[broj]}")

print("Prvi dio: ", int(sortirano[0]) * int(sortirano[1]) * int(sortirano[2]))

reverseorder = sorted(brojalica, key = lambda t: brojalica[t], reverse = False) 
print("Drugi dio: ", int(reverseorder[0]) * int(reverseorder[1]) * int(reverseorder[2]))