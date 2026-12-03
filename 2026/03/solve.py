map = []

while True:
    try:
        map.append(input())

    except EOFError:
        break

def is_square(x: int, y: int, size: int, rotation: int) -> bool:
    characters = (
        map[y][x + rotation],
        map[y + rotation][x + size - 1],
        map[y + size - 1][x + size - 1 - rotation],
        map[y + size - 1 - rotation][x]
    )

    return all(c == '#' for c in characters)

count = 0

for size in range(2, len(map) + 1):
    for y in range(len(map) - size + 1):
        for x in range(len(map) - size + 1):
            if is_square(x, y, size, 0):
                count += 1

print(count)

count = 0

for size in range(2, len(map) + 1):
    for rotation in range(size - 1):
        for y in range(len(map) - size + 1):
            for x in range(len(map) - size + 1):
                if is_square(x, y, size, rotation):
                    count += 1

print(count)
