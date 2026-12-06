from enum import Enum

class Boje(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


BrojBoja = 6

# Dijagonalna matrica udaljenosti
udaljenostBoja = [[0 for i in range(BrojBoja)] for j in range(BrojBoja)]
for i in range(BrojBoja):
    brojac = 1
    for j in range(i+1, i+BrojBoja+1):
        udaljenostBoja[i][j % BrojBoja] = brojac
        brojac += 1

print(udaljenostBoja)


file1 = open('Day02/input1.txt', 'r')
Line = file1.readline()
file1.close()


odBoje = Boje['r']
totalUdaljenost = 0

for c in Line.strip():
    doBoje = Boje[c]
    dist = udaljenostBoja[odBoje.value][doBoje.value]
    #print(odBoje, doBoje, dist)
    totalUdaljenost += dist
    odBoje = doBoje

print(totalUdaljenost)