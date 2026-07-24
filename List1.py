# List:

# Syntax : []
# Heterogeneous
# Ordered
# Indexed
# Data is Mutable
# List is Mutable
# Duplicate allowed

data = [10,90.67,"Hello",40,True]

print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data)

print(data[0])
print(data[1])
print(data[2])
print(data[3])

data[0] = 11
print("Changed data : ",data[0])

data.append(40)
print("Appended data : ",data[5])

print("Data display using loop : ")
for value in data:
    print(value)