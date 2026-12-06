from enum import Enum

# redoslijed boja za max udaljenost
# redoslijedBoja = [Boje['r'], Boje['v'], Boje['b'], Boje['g'], Boje['y'], Boje['o']]
class Boje(Enum):
    r = 0
    v = 1
    b = 2
    g = 3
    y = 4
    o = 5
    
    
    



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

brojacBoja = [0 for i in range(BrojBoja)]
for c in Line.strip():
    boja = Boje[c]
    brojacBoja[boja.value] += 1

print(brojacBoja)

prethodnaBoja = 0
totalUdaljenost = 6 * brojacBoja[0]
for i in range(1, BrojBoja):
    if brojacBoja[i] == 0:
        continue
    # dodaj put od prethodne boje do trenutne boje
    totalUdaljenost += udaljenostBoja[i][prethodnaBoja]
    prethodnaBoja = i
    # dodaj udaljenost između istih boja
    totalUdaljenost += 6 * (brojacBoja[i] - 1)



print(totalUdaljenost)