
def load_input(filename):
    grid = []
    with open(filename, 'r') as file:
        for line in file:
            # Convert each line into array of characters, strip newline
            grid.append(list(line.strip()))
    return grid

tree = "#"

grid = load_input('Day03/input1.txt')

squareCount = 0

for lineNum in range(len(grid)):
    line = grid[lineNum]
    
    for i in range(len(line)-1):
        if line[i] != tree:
            continue
    
        for j in range(i+1, len(line)):
            if line[j] != tree:
                continue

            treeDist = j - i
            matchingLineNum = lineNum + treeDist
            if matchingLineNum >= len(grid):
                break
            matchingLine = grid[matchingLineNum]
            if matchingLine[i] != tree:
                continue
            if(matchingLine[i] == tree and matchingLine[j] == tree):
                squareCount += 1


print(squareCount)