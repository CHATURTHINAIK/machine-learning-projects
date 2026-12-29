squares = [i**2 for i in range(11) if i % 2 == 0]

print(squares)

# A list of the lengths of the words in ["apple", "kiwi", "banana"]

fruits = ["apple", "kiwi", "banana"]

fruit_length = [len(fruit) for fruit in fruits]

print(fruit_length)

# A dict mapping each of those words to its length: {k: v for ...}

fruit_dict = {fruit : len(fruit) for fruit in fruits}

print(fruit_dict)

# A set of the first letters of your names list. Notice what happens to duplicates.

names = ['Aron', 'Abigail', 'Alexander', 'Amelia', 'Aria', 'Benjamin', 'Beatrice', 'Blake', 'Brooke', 'Charlotte', 'Clara', 'Christopher', 'Daisy', 'Diana', 'David', 'Emma', 'Evelyn', 'Maya', 'Micheal', 'Morgan', 'Sofia', 'Scarlette', 'Sophia']

set_fl = {name[0] for name in names}

print(set_fl)

# From a list of marks, keep only the ones that are 40 or higher

marks = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

above_40 = [mark for mark in marks if mark>=40]

print(above_40)