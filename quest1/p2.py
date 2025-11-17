with open("d2.txt", 'r+') as file:
    data = file.read().split("\n\n")
    names = data[0].split(",")
    seq = data[1].split(",")

idx = 0

for move in seq:
    idx += int(move[1:]) * (-1 if move[0] == "L" else 1)
    idx = idx % len(names)

print(names[idx])
