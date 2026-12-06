
file1 = open('Day04/input1.txt', 'r')
Lines = file1.readlines()
file1.close()
Line = ''.join([i.strip() for i in Lines])
print(Line)

def compare_parts(part1, part2):    
    for i in range(len(part1)):
        if part1[i] != '?' and part2[i] != '?' and part1[i] != part2[i]:
            return False
    return True


def all_parts_equal(parts):
    for i in range(len(parts)-1):
        pattern = parts[i]
        for j in range(i+1, len(parts)):
            if compare_parts(pattern, parts[j]) == False:
                return False
    return True



def count_instructions(line):
    count = 0

    for chunkLength  in range(1, len(line)):
        # rastavi liniju na delove duzine chunkLength
        parts = [line[i:i+chunkLength] for i in range(0, len(line), chunkLength)]

        parts[-1] = parts[-1].ljust(chunkLength, '?')
        
        if not all_parts_equal(parts):
            continue

        print(chunkLength, parts)
        return chunkLength #len(parts[0])

    print(len(line), line)
    return len(line)





total_instructions = 0
total_instructions += count_instructions(Line)
#total_instructions += count_instructions(Lines[0].strip())

print(total_instructions)