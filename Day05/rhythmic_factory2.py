
file1 = open('Day05/input1.txt', 'r')
Line = file1.readline()
file1.close()
operation_strings = Line.strip().split()

results = set("0")

def parse_operation(operation_string):
    stripped = operation_string[1:-1]
    print(stripped)

    if stripped == 'bksp':
        return lambda x: "0" if len(x) < 2 else x[:-1]

    if stripped == 'oct':
        return lambda x: oct(int(x))[2:]

    if len(stripped) == 4 and stripped[1:3] == "->":
        broj1 = stripped[0]
        broj2 = stripped[3]
        return lambda x: x.replace(broj1, broj2)
    
    if stripped.isdigit():
        return lambda x: stripped if x == "0" else x+stripped
    
    if stripped.startswith('*'):
        broj = int(stripped[1:])
        return lambda x: str(int(x) * broj)

    if stripped.startswith('/'):
        broj = int(stripped[1:])
        return lambda x: str(int(x) // broj)
    
    return lambda x: x




def napravi_klik(data):
    result = set()
    for i in range(len(operations)):
        klik_result = operations[i](data)
        if len(klik_result) <= 4:
            result.add(klik_result)
    return result

def klikaj():

    svi_brojevi = set("0")
    while len(svi_brojevi) > 0:
        data = svi_brojevi.pop()
        klik_result = napravi_klik(data)
        for d in klik_result:
            if d not in results:
                results.add(d)                
                svi_brojevi.add(d)





operations = [parse_operation(op) for op in operation_strings if op]
klikaj()



intresults = [int(r) for r in results]
#print(sorted(results))
print(sorted(intresults))
print(sum(int(r) for r in results))