# Dict :

# Syntax : { key : value}
# Heterogenous
# Ordered
# Indexed (not numeric use key)
# key duplicate allowed but old value of that key gets overwritten(Name)
# Value duplicate allowed
# Data mutable (value)

#data = {"Name" : "Let us C", "Author" : 340, "Price" : 340, "Publication" : "BPB Publication","Name" : "Let us C++"}


data = {"Name" : "Let us C", "Author" : "Y Kanetkar", "Price" : 340, "Publication" : "BPB Publication"}

print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data)

print(data["Author"])

data["Price"] = 400
print(data)