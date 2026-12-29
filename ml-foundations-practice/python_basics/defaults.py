# function with default parameters

def vote_eligibility(name='Unknown', age=15):
    if age >= 18:
        print(f"{name}, you are eligible to vote")

    else:
        print(f"{name}, you are not eligible to vote")

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# vote_eligibility(name, age)

def make_list(a, L=[]):
    L.append(a)
    return L

print(make_list(1))
print(make_list(2))
print(make_list(3))
print(make_list(4))