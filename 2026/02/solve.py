program = input()

pattern = "roygbv"
current_position = 0
current_color = "r"

def get_distance(current: str, next: str) -> int:
    distance = pattern.index(next) - pattern.index(current)

    if distance <= 0:
        distance += len(pattern)

    return distance

for character in program:
    current_position += get_distance(current_color, character)
    current_color = character

print(current_position)

instructions_dict = dict()

for character in program:
    if character not in instructions_dict:
        instructions_dict[character] = 0

    instructions_dict[character] += 1

current_color = "r"
current_position = 0

while len(instructions_dict) != 0:
    max_distance_character = ""
    max_distance = 0

    for character in instructions_dict:
        distance = get_distance(current_color, character)

        if distance > max_distance:
            max_distance_character = character
            max_distance = distance

    instructions_dict[max_distance_character] -= 1
    current_position += max_distance
    current_color = max_distance_character

    if instructions_dict[max_distance_character] == 0:
        del instructions_dict[max_distance_character]

print(current_position)
