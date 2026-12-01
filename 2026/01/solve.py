id_list = []

while True:
    try:
        id_list.append(int(input()))

    except EOFError:
        break

id_dict = dict()

for id in id_list:
    if id not in id_dict:
        id_dict[id] = 0

    id_dict[id] += 1

sorted_list = list(sorted(id_dict.items(), key=lambda item: item[1], reverse=True))
result = 1

for p in sorted_list[:3]:
    result *= p[0]

print(result)

result = 1

for p in sorted_list[-3:]:
    result *= p[0]

print(result)
