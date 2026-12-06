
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

        for rowNum in range(lineNum, len(grid)):
            secondLine = grid[rowNum]
            for j in range(i+1, len(secondLine)):
                if secondLine[j] != tree:
                    continue

                horizontalDist = j - i
                verticalDist = rowNum - lineNum


                leftRowNum = lineNum + horizontalDist
                leftColNum = i - verticalDist
                if leftRowNum >= len(grid):
                    continue
                if leftColNum < 0:
                    continue
                if grid[leftRowNum][leftColNum] != tree:
                    continue


                rightRowNum = rowNum + horizontalDist 
                rightColNum = j - verticalDist

                if rightRowNum >= len(grid):
                    continue
                
                if rightColNum < 0:
                    continue

                if grid[rightRowNum][rightColNum] != tree:
                    continue

                squareCount += 1


print(squareCount)