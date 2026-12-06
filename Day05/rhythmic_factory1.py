file1 = open('Day05/input1.txt', 'r')
Line = file1.readline()
file1.close()
operation_strings = Line.strip().split()

def parse_operation(operation_string):
    stripped = operation_string[1:-1]
    print(stripped)

    if stripped == 'bksp':
        return lambda x: x if x == "" else x[:-1]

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


    
operations = [parse_operation(op) for op in operation_strings if op]

results = []

for first_op in range(len(operations)):
    for second_op in range(len(operations)):
        for third_op in range(len(operations)):
            
            result = operations[first_op]("0")
            if result != "" and result not in results:
                results.append(result)
            
            result = operations[second_op](result)            
            if result != "" and result not in results:
                results.append(result)      
            
            result = operations[third_op](result)
            if result != "" and result not in results:
                results.append(result)
            print(f"Applying operations {first_op}, {second_op} and {third_op} gives result: {result}")



#print(operations[3]("81"))
#test="1->2"
#print(test[1:3])

print(operations)
intresults = [int(r) for r in results]
#print(sorted(results))
print(sorted(intresults))
print(sum(int(r) for r in results))