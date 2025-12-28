with open("input.txt", "r", encoding="utf-8") as f:
    account_numbers = [line.strip() for line in f.readlines()]

print("Вхідні дані:")
for number in account_numbers:
    print(number)

user_input = input("Введіть номер рахунку: ").strip()

print("Вихідні дані:")
if user_input in account_numbers:
    print("found")
else:
    print("not found")
