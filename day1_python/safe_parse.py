
while True:
    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("Could not convert data to an integer.")
    else:
        print(f"Age: {age}")
        break

try:
    filename = input("Enter file name: ")
    f = open(filename)
except FileNotFoundError as err:
    print("Error:", err)
else:
    print(f.read())
    f.close()