import sys

# the setrecursionlimit function is
# used to modify the default recursion
# limit set by python. Using this, 
# we can increase the recursion limit
# to satisfy our needs

sys.setrecursionlimit(10**6)



file1 = open('Day05/test1.txt', 'r')
Line = file1.readline()
file1.close()
operation_strings = Line.strip().split()

results = []

def parse_operation(operation_string):
    stripped = operation_string[1:-1]
    print(stripped)

    if stripped == 'bksp':
        return lambda x: "0" if len(x) < 2 else x[:-1]

    if stripped == 'oct':
        return lambda x: x if x == "" else oct(int(x))[2:]

    if len(stripped) == 4 and stripped[1:3] == "->":
        broj1 = stripped[0]
        broj2 = stripped[3]
        return lambda x: x.replace(broj1, broj2)
    
    if stripped.isdigit():
        return lambda x: stripped if x == "0" else x+stripped
    
    if stripped.startswith('*'):
        broj = int(stripped[1:])
        return lambda x: x if x == "" else str(int(x) * broj)

    if stripped.startswith('/'):
        broj = int(stripped[1:])
        return lambda x: x if x == "" else str(int(x) // broj)
    
    return lambda x: x



def prebroji_brojeve(initial, level):
    print(level, initial)
    result = initial
    for operation in range(len(operations)):
        newresult = operations[operation](result)
        if len(newresult) <= 4:
            result = newresult
        if result == "":
            result = "0"
      

        if result not in results:
            results.append(result)
        else:
            continue
        prebroji_brojeve(result, level + 1 )
        
        


    
operations = [parse_operation(op) for op in operation_strings if op]


prebroji_brojeve( "0", 0)

intresults = [int(r) for r in results]
#print(sorted(results))
print(sorted(intresults))
print(sum(int(r) for r in results))