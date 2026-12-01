nums = []
with open("day1_input.txt", "r") as f:
    lines = f.readlines()
    for l in lines:
        nums.append(int(l.strip()))

seen = {}

for n in nums:
    if n in seen:
        seen[n] = seen[n] + 1
    else:
        seen[n] = 1

counts = [(n, count) for n, count in seen.items()]

arranged = sorted(counts, key=lambda c: c[1])

top_3 = arranged[-3:]

print(f"Top 3: {top_3}")

total = 1
for n, count in top_3:
    total *= n

print(f"Total: {total}")


bottom_3 = arranged[:3]
print(f"Bottom 3: {bottom_3}")

total = 1
for n, count in bottom_3:
    total *= n

print(f"Total: {total}")
