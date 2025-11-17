with open("d3.txt", 'r+') as file:
    data = file.read().split("\n\n")
    names = data[0].split(",")
    seq = data[1].split(",")

for move in seq:
    idx = int(move[1:]) * (-1 if move[0] == "L" else 1)
    idx = idx % len(names)
    names[0], names[idx] = names[idx], names[0]

print(names[0])
