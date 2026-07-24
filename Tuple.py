# Tuple:

# Syntax : ()
# Heterogenuos
# Ordered
# Indexed
# Data is immutable
# Tuple is immutable
# Duplicate allowed

data = (10,"Hello",90.67,True,10)

print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data)

print(data[0])
print(data[1])

#data[0] = 11

print("Data display using loop : ")
for value in data:
    print(value)

print("Data display using indexing : ")
for i in range(len(data)):
    print(data[i])