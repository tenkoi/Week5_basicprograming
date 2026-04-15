student = {"name": "Ali" , "age": 20}
print(student["name"])


# Function zip()

names = ["Ali" , "John"]
scores = [80, 90]

for n,s in zip(names, scores):
    print(n,s)