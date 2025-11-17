with open("d1.txt", 'r+') as file:
    data = file.read().split("\n\n")
    names = data[0].split(",")
    seq = data[1].split(",")

idx = 0

for move in seq:
    idx += int(move[1:]) * (-1 if move[0] == "L" else 1)
    idx = min(len(names)-1, max(0, idx))

print(names[idx])
