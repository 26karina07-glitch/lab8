with open("input.txt", "r", encoding="utf-8") as f:
    numbers = list(map(int, f.read().split()))

for num in numbers:
    print(num)

total = sum(numbers)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(str(total))

print(total)
