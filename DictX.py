data = {"Name" : "Let us C", "Author" : "Y Kanetkar", "Price" : 340,"Publication" : "BPB Publication"}

print("Loop to display keys : ")
for x in data:
    print(x)

print("Loop to display values : ")
for x in data.values():
    print(x)

print("Loop to display key and value : ")
for x,y in data.items():
    print(x,y)