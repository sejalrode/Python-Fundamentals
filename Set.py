# Set:

# Syntax : {}
# Heterogenous
# Unordered
# No indexing
# Duplicate not allowed
# Set is mutable
# Data is mutable

data = {10,90.67,"Hello",True,10}

print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data)

data.add(71)
print(data)

data.remove(10)
print(data)

print("Data display using loop : ")
for value in data : 
    print(value)

#print(data[0])

