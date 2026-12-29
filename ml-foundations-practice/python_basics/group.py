names = ['Aron', 'Abigail', 'Alexander', 'Amelia', 'Aria', 'Benjamin', 'Beatrice', 'Blake', 'Brooke', 'Charlotte', 'Clara', 'Christopher', 'Daisy', 'Diana', 'David', 'Emma', 'Evelyn', 'Maya', 'Micheal', 'Morgan', 'Sofia', 'Scarlette', 'Sophia']

group = {}

for name in names:
    l = name[0]
    if l in group:
        group[l].append(name)
    else:
        group[l] = [name]

# print(group)

for k, v in group.items():
    print(f"Names with letter {k} are:")
    print(v)